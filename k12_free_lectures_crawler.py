#!/usr/bin/env python3
"""
idk-lop10 - K12Online "Bài giảng học tự do" Full Crawler
Crawls ALL pages of "Bài giảng học tự do" (teacherList) across all subjects,
extracts every attachment & media type: PDF, DOCX/DOC, PPTX/PPT, XLSX/XLS,
ZIP/RAR, standalone images (PNG/JPG/WEBP), and SCORM/ActivePresenter slides.
Saves into ~/Projects/idk-lop10/<subject>/bai_giang_tu_do/<lecture_title>/
"""

import os
import re
import sys
import json
import asyncio
import urllib.parse
import requests
import img2pdf
from pathlib import Path
from playwright.async_api import async_playwright

USERNAME = os.environ.get("K12_USER", "")
PASSWORD = os.environ.get("K12_PASS", "")
BASE_DIR = Path(__file__).resolve().parent

SUBJECT_FOLDER_MAP = {
    "hóa học": "idk-hoa",
    "ngữ văn": "idk-van",
    "lịch sử": "idk-lich-su",
    "tin học": "idk-tin",
    "sinh học": "idk-sinh",
    "vật lí": "idk-vat-li",
    "vật lý": "idk-vat-li",
    "toán": "idk-toan",
    "toán học": "idk-toan",
    "tiếng anh": "idk-tieng-anh",
    "địa lí": "idk-dia-li",
    "địa lý": "idk-dia-li",
    "giáo dục kinh tế": "idk-gddp",
    "gdkt": "idk-gddp",
    "giáo dục địa phương": "idk-gddp",
    "giáo dục thể chất": "idk-gdtc",
    "giáo dục quốc phòng": "idk-gdqp",
}

FILE_EXTS = (
    ".pdf", ".docx", ".doc", ".pptx", ".ppt", ".xlsx", ".xls",
    ".zip", ".rar", ".7z", ".png", ".jpg", ".jpeg", ".webp", ".gif", ".mp3"
)

def sanitize_filename(name: str, max_len: int = 110) -> str:
    name = re.sub(r'[\\/*?:"<>|\r\n\t]+', ' ', name)
    name = re.sub(r'\s+', '_', name.strip())
    return name[:max_len].strip("_") or "untitled"

def subject_to_folder(subject_text: str) -> str:
    low = subject_text.lower()
    for k, folder in SUBJECT_FOLDER_MAP.items():
        if k in low:
            return folder
    return "idk-khac"

def resolve_url(url: str, base: str = "https://hcm.k12online.vn") -> str:
    if not url:
        return ""
    url = url.strip()
    if url.startswith("//"):
        return "https:" + url
    if url.startswith("/"):
        return base + url
    return url

def extract_embedded_urls(html: str) -> set[str]:
    urls = set()
    # Direct absolute URLs with target extensions — ONLY real uploaded content
    for m in re.findall(r'https?://[^\s"\'<>\\]+', html):
        low = m.lower()
        clean = low.split("?")[0]
        # Office / Google viewer ?src= or ?url=
        if "view.officeapps.live.com" in low or "docs.google.com/gview" in low:
            parsed = urllib.parse.urlparse(m)
            qs = urllib.parse.parse_qs(parsed.query)
            for key in ("src", "url"):
                if key in qs and qs[key]:
                    urls.add(urllib.parse.unquote(qs[key][0]))
            continue
        if any(clean.endswith(ext) for ext in FILE_EXTS):
            # Only keep real uploaded lecture content (skip static UI icons/thumbnails)
            if "/upload/" in low and not any(skip in low for skip in (
                "loading.gif", "logo", "favicon", "avatar", "no-image",
                "static.k12online.vn/publish/thumbnail", "static.k12online.vn/common",
                "/images/icon", "ic_app-"
            )):
                urls.add(m)
    # Relative /upload/... URLs
    for m in re.findall(r'["\'](/upload/[^"\'<>\\]+)["\']', html):
        clean = m.split("?")[0].lower()
        if any(clean.endswith(ext) for ext in FILE_EXTS) and "loading.gif" not in clean:
            urls.add("https://hcm.k12online.vn" + m)
    return urls

def download_file(session: requests.Session, url: str, dest_dir: Path, prefix: str = "") -> Path | None:
    try:
        parsed = urllib.parse.urlparse(url)
        raw_name = urllib.parse.unquote(os.path.basename(parsed.path))
        if not raw_name or "." not in raw_name:
            return None
        stem, ext = os.path.splitext(raw_name)
        ext = ext.lower()
        if ext not in FILE_EXTS:
            return None
        fname = sanitize_filename(f"{prefix}_{stem}" if prefix else stem) + ext
        dest = dest_dir / fname
        if dest.exists() and dest.stat().st_size > 500:
            print(f"      [SKIP] {dest.name}")
            return dest
        r = session.get(url, timeout=45, allow_redirects=True)
        if r.status_code == 200 and len(r.content) > 500:
            # Skip tiny HTML error pages masquerading as files
            if r.content[:15].lower().startswith((b"<!doctype html", b"<html")):
                return None
            dest.write_bytes(r.content)
            print(f"      [✓] {dest.name} ({len(r.content)/1024:.1f} KB)")
            return dest
    except Exception as e:
        print(f"      [!] Lỗi tải {url[:70]}: {e}")
    return None

async def crawl_free_lectures():
    if not USERNAME or not PASSWORD:
        print("[!] Thiếu biến môi trường K12_USER hoặc K12_PASS.")
        return

    print("=" * 68)
    print(f"[*] CÀO TOÀN BỘ BÀI GIẢNG HỌC TỰ DO (ALL FILES): {USERNAME}")
    print("=" * 68)

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=True,
            args=["--no-sandbox", "--disable-setuid-sandbox", "--disable-dev-shm-usage"]
        )
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
            viewport={"width": 1440, "height": 900},
            locale="vi-VN"
        )
        page = await context.new_page()

        # 1. Login
        print("\n[Bước 1/4] Đăng nhập K12Online...")
        await page.goto("https://k12online.vn", wait_until="domcontentloaded", timeout=45000)
        await page.wait_for_selector("input[name='fields[username]']", timeout=15000)

        login_res = await page.evaluate("""
            async ({ username, password }) => {
                const token = document.querySelector('input[name="securityToken"]')?.value || '';
                const form = new FormData();
                form.append('fields[username]', username);
                form.append('fields[password]', password);
                form.append('remember', '1');
                form.append('securityToken', token);
                const res = await fetch('/api/LMS/K12/Member/login', {
                    method: 'POST', body: form,
                    headers: { 'X-Requested-With': 'XMLHttpRequest' }
                });
                return await res.json();
            }
        """, {"username": USERNAME, "password": PASSWORD})

        redirect_url = login_res.get("redirectURL")
        if not redirect_url:
            print("[!] Đăng nhập thất bại.")
            await browser.close()
            return

        await page.goto(redirect_url, wait_until="domcontentloaded", timeout=45000)
        await page.wait_for_timeout(2000)
        print("[+] Đăng nhập thành công!")

        # Build authenticated requests.Session
        cookies = await context.cookies()
        session = requests.Session()
        session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
            "Referer": "https://hcm.k12online.vn/",
        })
        for c in cookies:
            session.cookies.set(c["name"], c["value"], domain=c.get("domain", ""))

        # 2. Collect ALL lectures across all pages of "Bài giảng học tự do"
        list_url = "https://hcm.k12online.vn/79000703/page/LMS/Lesson/Student/teacherList?&menuId=5f1e5bf0eac02a13410dad33&m=6741897b47524b9163009454&site=2003571"
        print(f"\n[Bước 2/4] Quét toàn bộ danh sách Bài giảng học tự do...")
        await page.goto(list_url, wait_until="networkidle", timeout=45000)
        await page.wait_for_timeout(2500)

        # Switch itemsPerPage to 100 so ALL lectures load on page 1
        try:
            await page.evaluate("""() => {
                if (window.VHV && VHV.App && VHV.App.modules) {
                    Object.values(VHV.App.modules).forEach(m => {
                        if (m && typeof m.reload === 'function') {
                            m.itemsPerPage = 100;
                            m.reload();
                        }
                    });
                }
            }""")
            await page.wait_for_timeout(3500)
        except Exception:
            pass

        rows = await page.evaluate("""() => {
            const out = [];
            document.querySelectorAll('table tbody tr[data-id]').forEach(tr => {
                const id = tr.getAttribute('data-id') || '';
                if (!id) return;
                const txt = tr.innerText || '';
                const mSub = txt.match(/Môn học:\\s*([^\\n]+)/i);
                const subject = mSub ? mSub[1].trim() : 'Khác';
                const titleEl = tr.querySelector('.title-ant strong a, .title-ant a, td[data-column-index="4"] strong, td:nth-child(4) a');
                const title = (titleEl ? titleEl.innerText : txt.split('\\n')[0]).trim() || ('Bai_giang_' + id);
                out.push({ id, title, subject });
            });
            return out;
        }""")

        # Resolve real learn URLs via VHV.Model('LMS.Learning.Lesson.learn')
        lectures = []
        seen_ids = set()
        for r in rows:
            lid = r["id"]
            if lid in seen_ids:
                continue
            seen_ids.add(lid)
            link = await page.evaluate("""(lid) => new Promise(resolve => {
                try {
                    VHV.Model('LMS.Learning.Lesson.learn')({ id: lid, options: { showConfirmInfo: 1 } }, function(resp) {
                        if (typeof resp === 'string') resp = JSON.parse(resp);
                        resolve(resp && resp.link ? resp.link : '');
                    });
                } catch(e) { resolve(''); }
            })""", lid)
            if link:
                lectures.append({
                    "id": lid,
                    "title": r["title"],
                    "subject": r["subject"],
                    "url": resolve_url(link),
                })

        print(f"  Đã lấy link học cho {len(lectures)}/{len(rows)} bài giảng tự do.")

        print(f"\n[+] Tổng cộng phát hiện {len(lectures)} bài giảng học tự do.")

        # 3. Visit each lecture and extract ALL attachments & media
        print("\n[Bước 3/4] Trích xuất toàn bộ học liệu (PDF, DOCX, PPTX, XLSX, Ảnh, SCORM)...")
        total_files = 0
        summary_by_subject = {}

        for idx, lec in enumerate(lectures, 1):
            sub_folder = subject_to_folder(lec["subject"])
            lec_slug = sanitize_filename(lec["title"], max_len=80)
            dest_dir = BASE_DIR / sub_folder / "bai_giang_tu_do" / lec_slug
            dest_dir.mkdir(parents=True, exist_ok=True)

            print(f"\n  [{idx}/{len(lectures)}] [{lec['subject']}] {lec['title'][:65]}")
            captured_net_urls = set()

            def on_response(resp):
                u = resp.url
                clean = u.split("?")[0].lower()
                if any(clean.endswith(ext) for ext in FILE_EXTS) and "/upload/" in u.lower():
                    captured_net_urls.add(u)

            page.on("response", on_response)
            try:
                await page.goto(lec["url"], wait_until="domcontentloaded", timeout=30000)
                await page.wait_for_timeout(3000)

                # Refresh cookies in case domain changed
                for c in await context.cookies():
                    session.cookies.set(c["name"], c["value"], domain=c.get("domain", ""))

                # Find all sub-items / topics in the lecture sidebar
                sub_items = await page.evaluate("""() => {
                    const els = Array.from(document.querySelectorAll(
                        'a[data-type], .list-courseware a, .lesson-item a, .topic-item a, .courseware-item, [data-courseware-id], .sidebar-lesson a'
                    ));
                    return els.map((el, i) => ({
                        idx: i,
                        text: (el.innerText || el.getAttribute('title') || '').trim().split('\\n')[0].slice(0, 60),
                        href: el.getAttribute('href') || '',
                        dtype: el.getAttribute('data-type') || ''
                    }));
                }""")

                # Collect URLs from main page first
                all_urls = set(extract_embedded_urls(await page.content()))
                scorm_bases = set()

                async def scan_current_view(label_prefix: str = ""):
                    html = await page.content()
                    all_urls.update(extract_embedded_urls(html))
                    # Check iframes (PDF, Office, SCORM)
                    for fr in await page.locator("iframe").all():
                        src = await fr.get_attribute("src")
                        if not src:
                            continue
                        full_src = resolve_url(src)
                        if "view.officeapps.live.com" in full_src or "docs.google.com/gview" in full_src:
                            parsed = urllib.parse.urlparse(full_src)
                            qs = urllib.parse.parse_qs(parsed.query)
                            for key in ("src", "url"):
                                if key in qs and qs[key]:
                                    all_urls.add(urllib.parse.unquote(qs[key][0]))
                        elif any(full_src.split("?")[0].lower().endswith(ext) for ext in FILE_EXTS):
                            all_urls.add(full_src)
                        elif "/upload/" in full_src and full_src.endswith(".html"):
                            scorm_bases.add((label_prefix or lec_slug, full_src.rsplit("/", 1)[0]))

                await scan_current_view()

                # Click through sub-items if present (up to 25 per lecture)
                clickable_loc = page.locator(
                    "a[data-type], .list-courseware a, .lesson-item a, .topic-item a, [data-courseware-id]"
                )
                cnt = min(await clickable_loc.count(), 25)
                for ci in range(cnt):
                    try:
                        el = clickable_loc.nth(ci)
                        label = sanitize_filename((await el.inner_text()).strip().split("\n")[0], 40)
                        href = await el.get_attribute("href")
                        if href and href.startswith("http"):
                            await page.goto(href, wait_until="domcontentloaded", timeout=20000)
                        else:
                            await el.click(timeout=5000)
                        await page.wait_for_timeout(2000)
                        await scan_current_view(label)
                    except Exception:
                        continue

                all_urls.update(captured_net_urls)

                # Download all discovered direct files (PDF, DOCX, PPTX, XLSX, images, etc.)
                lec_count = 0
                for u in sorted(all_urls):
                    saved = download_file(session, u, dest_dir)
                    if saved:
                        lec_count += 1
                        total_files += 1

                # Extract SCORM / ActivePresenter slide PNGs -> PDF
                for s_label, base_pkg in scorm_bases:
                    pdf_dest = dest_dir / f"{sanitize_filename(s_label)}_slides.pdf"
                    if pdf_dest.exists() and pdf_dest.stat().st_size > 10000:
                        print(f"      [SKIP] {pdf_dest.name}")
                        continue
                    session.headers["Referer"] = f"{base_pkg}/index.html"
                    slide_images = []
                    for s_idx in range(10000, 10080):
                        img_url = f"{base_pkg}/resources/res_{s_idx:05d}.png"
                        try:
                            r_img = session.get(img_url, timeout=8)
                            if r_img.status_code == 200 and len(r_img.content) > 1000:
                                slide_images.append(r_img.content)
                            else:
                                break
                        except Exception:
                            break
                    if slide_images:
                        pdf_dest.write_bytes(img2pdf.convert(slide_images))
                        print(f"      [✓] {pdf_dest.name} ({len(slide_images)} slides, {pdf_dest.stat().st_size/1048576:.2f} MB)")
                        lec_count += 1
                        total_files += 1

                # Remove empty folder if nothing was downloaded
                if not any(dest_dir.iterdir()):
                    dest_dir.rmdir()
                else:
                    summary_by_subject[sub_folder] = summary_by_subject.get(sub_folder, 0) + lec_count

            except Exception as e:
                print(f"    [!] Lỗi xử lý bài giảng: {e}")
            finally:
                page.remove_listener("response", on_response)

        print("\n" + "=" * 68)
        print(f"[Bước 4/4] HOÀN TẤT! Đã tải/xác nhận {total_files} file từ {len(lectures)} bài giảng tự do.")
        for k, v in sorted(summary_by_subject.items()):
            print(f"  - {k}/bai_giang_tu_do/: {v} files")
        print("=" * 68)
        await browser.close()

if __name__ == "__main__":
    asyncio.run(crawl_free_lectures())
