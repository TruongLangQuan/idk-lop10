---
title: "Ôn Tập Cuối Học Kì 1 — Vật Lí 10 (KNTT)"
subject: "Vật lí 10 (GDPT 2018 — Kết Nối Tri Thức)"
exam: "Kiểm tra cuối HK1 năm học 2026–2027 (45 phút)"
created: 2026-12-14
tags:
  - vatli10
  - hk1
  - on-tap
---

# Ôn Tập Cuối Học Kì 1 — Vật Lí 10 (KNTT)

## 0. Cấu Trúc Đề & Chiến Lược Phân Bổ Thời Gian (45 Phút — 10,0 Điểm)

| Phần | Số câu | Điểm | Thời gian gợi ý | Trọng tâm theo ma trận |
| :--- | :---: | :---: | :---: | :--- |
| **Phần I: Trắc nghiệm (4 chọn 1)** | 16 câu (C1–C16) | 4,0 đ (`0,25 đ/câu`) | ~16 phút | 9 Biết, 5 Hiểu, 2 Vận dụng (C8 Ném ngang, C13 ĐL 2–3 Newton) |
| **Phần II: Đúng – Sai** | 4 câu (16 ý) | 4,0 đ (`1,0 đ/câu`) | ~16 phút | **Câu 1, 2, 3 định tính** (CĐTBĐĐ, Rơi tự do, Newton + Ma sát); **Câu 4 có tính toán** (Chuyển động ném ngang) |
| **Phần III: Trả lời ngắn** | 4 câu (Câu 1–4) | 2,0 đ (`0,5 đ/câu`) | ~10 phút | **100% Vận dụng tính ra số cụ thể** (làm tròn 1–2 chữ số thập phân): C1 CĐTBĐĐ, C2 Rơi tự do, C3 ĐL 2–3 Newton, C4 Lực ma sát |
| **Rà soát bài** | — | — | ~3 phút | Kiểm tra đơn vị SI (`m`, `s`, `m/s`, `m/s²`, `kg`, `N`) và dấu gia tốc |

> **Trọng số lớn nhất trong đề:** Chuyển động biến đổi (**20%**) + Ba định luật Newton (**20%**) + Sự rơi tự do (**17,5%**) + Chuyển động ném (**17,5%**) = **75% tổng điểm**.

---

## CHƯƠNG 2. ĐỘNG HỌC (60% — 6,0 điểm)

### 1. Mô Tả Chuyển Động (5% — TN: C1 Biết, C2 Hiểu)

#### Kiến thức & Công thức
- **Quãng đường ($s$):** Đại lượng **vô hướng**, luôn không âm ($s \ge 0$), bằng tổng độ dài quỹ đạo vật đi được.
- **Độ dịch chuyển ($\vec{d}$):** Đại lượng **vectơ**, nối từ vị trí đầu đến vị trí cuối.
  - Chỉ khi vật đi thẳng **không đổi chiều** thì $d = s$. Nếu có quay đầu thì $|d| < s$ (đi 1 vòng khép kín: $d = 0$, $s > 0$).
- **Tốc độ trung bình ($v_{\text{tb}}$):** Đại lượng vô hướng:
  $$v_{\text{tb}} = \frac{s}{t} \quad (\text{đơn vị SI: } \text{m/s}; \; 1\,\text{m/s} = 3{,}6\,\text{km/h})$$
- **Vận tốc trung bình ($\vec{v}$):** Đại lượng vectơ:
  $$\vec{v} = \frac{\vec{d}}{\Delta t} \quad \Rightarrow \quad v = \frac{\Delta d}{\Delta t}$$
- **Đọc đồ thị độ dịch chuyển – thời gian ($d - t$):**
  - Đường thẳng đi lên: chuyển động thẳng đều theo chiều dương ($v > 0$).
  - Đường thẳng nằm ngang: vật **đứng yên** ($v = 0$).
  - Đường thẳng đi xuống: chuyển động thẳng đều ngược chiều dương ($v < 0$).
  - **Độ dốc (hệ số góc)** của đồ thị $d - t$ bằng vận tốc: $v = \frac{d_2 - d_1}{t_2 - t_1}$.
- **Phương pháp đo tốc độ:**
  - *Đồng hồ bấm giây:* đơn giản, rẻ nhưng sai số phản xạ lớn.
  - *Cổng quang điện + đồng hồ đo thời gian hiện số:* chính xác cao (đo $\Delta t$ cỡ ms), dùng trong phòng thí nghiệm.
  - *Súng bắn tốc độ / camera tốc độ:* đo tức thời từ xa, ứng dụng giao thông.

#### Bẫy hay sai
- Nhầm độ lớn độ dịch chuyển với quãng đường khi vật quay đầu (vd: đi 40 m về phía Đông rồi quay lại 10 m về phía Tây → $s = 50\,\text{m}$, nhưng $d = 30\,\text{m}$).
- Quên đổi $\text{km/h} \rightarrow \text{m/s}$ (chia cho $3{,}6$).

---

### 2. Chuyển Động Biến Đổi (20% — TN: C3, C4 | Đ–S: Câu 1a–d | TLN: Câu 1)

#### Kiến thức & Công thức
- **Gia tốc ($\vec{a}$):** Đặc trưng cho độ nhanh/chậm của sự biến đổi vận tốc (đơn vị: $\text{m/s}^2$):
  $$a = \frac{\Delta v}{\Delta t} = \frac{v - v_0}{t - t_0}$$
- **Nhận biết loại chuyển động qua dấu của $a$ và $v$:**
  - **Nhanh dần đều:** $\vec{a}$ cùng chiều $\vec{v} \iff a \cdot v > 0$.
  - **Chậm dần đều:** $\vec{a}$ ngược chiều $\vec{v} \iff a \cdot v < 0$.
- **3 công thức cốt lõi của chuyển động thẳng biến đổi đều (CĐTBĐĐ):**
  $$v = v_0 + at$$
  $$d = v_0 t + \frac{1}{2}at^2$$
  $$v^2 - v_0^2 = 2ad$$
- **Đọc đồ thị vận tốc – thời gian ($v - t$):**
  - Đường thẳng nằm ngang: chuyển động thẳng đều ($a = 0$).
  - **Độ dốc** của đồ thị $v - t$ là **gia tốc**: $a = \frac{v_2 - v_1}{t_2 - t_1}$.
  - **Diện tích hình phẳng** giới hạn bởi đồ thị $v - t$ và trục $Ot$ là **độ dịch chuyển $d$** (hình chữ nhật, tam giác, hình thang: $S = \frac{(v_0 + v)}{2} \cdot \Delta t$).

#### Bẫy hay sai
- Nghĩ cứ $a < 0$ là chậm dần đều → **SAI!** Nếu vật đang đi theo chiều âm ($v < 0$) và $a < 0$ thì $a \cdot v > 0$ là **nhanh dần đều** theo chiều âm.
- Khi xe hãm phanh đến khi dừng hẳn: đặt $v = 0$, gia tốc $a$ trái dấu $v_0$ ($a < 0$ nếu chọn chiều chuyển động là chiều dương).

#### Ví dụ mẫu (TLN — Câu 1)
> **Bài:** Một ô tô đang chạy với tốc độ $54\,\text{km/h}$ thì hãm phanh chuyển động chậm dần đều, sau $5\,\text{s}$ thì dừng hẳn. Tính quãng đường xe đi được từ lúc hãm phanh đến khi dừng (đơn vị: $\text{m}$).
> **Giải:**
> - $v_0 = 54\,\text{km/h} = 15\,\text{m/s}$, $v = 0$, $t = 5\,\text{s}$.
> - Gia tốc: $a = \frac{0 - 15}{5} = -3\,\text{m/s}^2$.
> - Quãng đường: $d = v_0 t + \frac{1}{2}at^2 = 15 \cdot 5 + \frac{1}{2}(-3)\cdot 5^2 = 75 - 37{,}5 = 37{,}5\,\text{m}$.
> - *(Cách nhanh bằng diện tích đồ thị $v-t$: $d = \frac{15 + 0}{2} \cdot 5 = 37{,}5\,\text{m}$.)*

---

### 3. Sự Rơi Tự Do (17,5% — TN: C5 | Đ–S: Câu 2a–d | TLN: Câu 2)

#### Kiến thức & Công thức
- **Khái niệm:** Sự rơi chỉ dưới tác dụng của **trọng lực** (bỏ qua sức cản không khí).
- **Đặc điểm:** Phương thẳng đứng, chiều từ trên xuống, là chuyển động **thẳng nhanh dần đều** với $v_0 = 0$ và gia tốc $g \approx 9{,}8\,\text{m/s}^2$ (hoặc $10\,\text{m/s}^2$ tùy đề cho).
- **Công thức:**
  $$v = gt \qquad;\qquad h = \frac{1}{2}gt^2 \qquad;\qquad v^2 = 2gh$$
  - Thời gian rơi từ độ cao $h$: $t = \sqrt{\frac{2h}{g}}$.
  - Tốc độ chạm đất: $v = \sqrt{2gh}$.
- **Ảnh hưởng của sức cản không khí (Đ–S 2c, 2d):**
  - Trong chân không (ống Newton): viên bi chì và lông chim rơi **nhanh như nhau** (chạm đáy cùng lúc).
  - Trong không khí: vật nhẹ, diện tích cản lớn (lông chim, tờ giấy phẳng) rơi chậm hơn do lực cản không khí lớn so với trọng lực; nếu vo tròn tờ giấy thì rơi gần như rơi tự do.
- **Thí nghiệm đo $g$:** Dùng nam châm điện thả viên bi thép, cổng quang điện + đồng hồ hiện số đo thời gian rơi $t$ ứng với độ cao $s$, tính $g = \frac{2s}{t^2}$ (lặp nhiều lần lấy trung bình).

#### Bẫy hay sai
- Nghĩ vật nặng luôn rơi nhanh hơn vật nhẹ → **SAI** trong rơi tự do (gia tốc $g$ không phụ thuộc khối lượng $m$).
- Dạng bài quãng đường rơi trong **giây cuối cùng** (hoặc $1\,\text{s}$ cuối): $\Delta h = h(t) - h(t - 1) = \frac{1}{2}g\big[t^2 - (t-1)^2\big]$.

#### Ví dụ mẫu (TLN — Câu 2)
> **Bài:** Thả rơi tự do một hòn đá từ độ cao $45\,\text{m}$, lấy $g = 10\,\text{m/s}^2$. Tính tốc độ của hòn đá ngay trước khi chạm đất (m/s).
> **Giải:** $v = \sqrt{2gh} = \sqrt{2 \cdot 10 \cdot 45} = \sqrt{900} = 30\,\text{m/s}$.

---

### 4. Chuyển Động Ném Ngang (17,5% — TN: C6, C7, C8 | Đ–S: Câu 4a–d có tính toán)

#### Kiến thức & Công thức
Chọn gốc tọa độ $O$ tại vị trí ném, trục $Ox$ nằm ngang theo chiều $\vec{v}_0$, trục $Oy$ thẳng đứng hướng xuống:
- **Theo phương ngang ($Ox$):** Chuyển động **thẳng đều** ($a_x = 0$):
  $$v_x = v_0 \qquad;\qquad x = v_0 t$$
- **Theo phương thẳng đứng ($Oy$):** **Rơi tự do** ($a_y = g$):
  $$v_y = gt \qquad;\qquad y = \frac{1}{2}gt^2$$
- **Phương trình quỹ đạo:** $y = \frac{g}{2v_0^2}x^2$ → quỹ đạo là **một nhánh parabol**.
- **Thời gian bay (chạm đất khi $y = h$):**
  $$t = \sqrt{\frac{2h}{g}} \quad \text{(chỉ phụ thuộc độ cao } h\text{, KHÔNG phụ thuộc } v_0\text{!)}$$
- **Tầm xa ($L$):**
  $$L = v_0 t = v_0 \sqrt{\frac{2h}{g}}$$
- **Vận tốc tại thời điểm $t$ (hoặc lúc chạm đất):**
  $$v = \sqrt{v_x^2 + v_y^2} = \sqrt{v_0^2 + (gt)^2} = \sqrt{v_0^2 + 2gh}$$

#### Bẫy hay sai (Rất hay ra trong Đ–S Câu 4!)
- **Bẫy kinh điển:** Một vật thả rơi tự do và một vật ném ngang cùng độ cao $h$ → **chạm đất cùng một lúc** (vì $t = \sqrt{2h/g}$ không phụ thuộc $v_0$).
- Nhầm vận tốc chạm đất chỉ là $v_y = gt$ → **SAI!** Phải tổng hợp hai thành phần vuông góc: $v = \sqrt{v_0^2 + v_y^2}$.

#### Ví dụ mẫu (Đ–S — Câu 4)
> **Tình huống:** Ném ngang một quả bóng từ độ cao $h = 20\,\text{m}$ với vận tốc ban đầu $v_0 = 15\,\text{m/s}$, lấy $g = 10\,\text{m/s}^2$, bỏ qua sức cản không khí.
> - a) *(Biết)* Quỹ đạo của quả bóng là một nhánh parabol. → **Đúng**.
> - b) *(Hiểu)* Thành phần vận tốc theo phương ngang giảm dần theo thời gian. → **Sai** ($v_x = v_0 = 15\,\text{m/s}$ không đổi).
> - c) *(Vận dụng)* Thời gian bóng bay đến khi chạm đất là $2\,\text{s}$ và tầm xa đạt $30\,\text{m}$. → **Đúng** ($t = \sqrt{2\cdot 20/10} = 2\,\text{s}$; $L = 15 \cdot 2 = 30\,\text{m}$).
> - d) *(Vận dụng)* Tốc độ quả bóng lúc chạm đất là $25\,\text{m/s}$. → **Đúng** ($v_y = 10\cdot 2 = 20\,\text{m/s} \Rightarrow v = \sqrt{15^2 + 20^2} = 25\,\text{m/s}$).

---

## CHƯƠNG 3. ĐỘNG LỰC HỌC — ĐẾN HẾT LỰC MA SÁT (40% — 4,0 điểm)

### 5. Tổng Hợp Và Phân Tích Lực (5% — TN: C9 Biết, C10 Hiểu)

- **Tổng hợp lực:** Thay thế các lực tác dụng đồng thời lên cùng một vật bằng một hợp lực duy nhất có tác dụng giống hệt: $\vec{F} = \vec{F}_1 + \vec{F}_2$ (theo **quy tắc hình bình hành**).
- **3 trường hợp tính nhanh hay thi:**
  - Cùng phương, **cùng chiều** ($\alpha = 0^\circ$): $F = F_1 + F_2$ (lớn nhất).
  - Cùng phương, **ngược chiều** ($\alpha = 180^\circ$): $F = |F_1 - F_2|$ (nhỏ nhất).
  - **Vuông góc** ($\alpha = 90^\circ$): $F = \sqrt{F_1^2 + F_2^2}$.
  - Điều kiện tồn tại hợp lực: $|F_1 - F_2| \le F \le F_1 + F_2$.
- **Phân tích lực theo 2 phương vuông góc:**
  $$F_x = F\cos\alpha \qquad;\qquad F_y = F\sin\alpha$$

---

### 6. Ba Định Luật Newton Về Chuyển Động (20% — TN: C11, C12, C13 | Đ–S: Câu 3a–c | TLN: Câu 3)

- **Định luật 1 Newton (Quán tính):** Nếu vật không chịu tác dụng của lực nào hoặc chịu tác dụng của các lực có hợp lực bằng $\vec{0}$, thì vật đang đứng yên sẽ tiếp tục đứng yên, đang chuyển động sẽ tiếp tục **chuyển động thẳng đều**.
  - *Quán tính:* Tính chất bảo toàn trạng thái đứng yên hay chuyển động. **Khối lượng $m$** là đại lượng đặc trưng cho mức quán tính ($m$ càng lớn, quán tính càng lớn).
  - *Giải thích thực tế (Đ–S 3c):* Xe phanh gấp người lao về phía trước (do quán tính muốn giữ nguyên vận tốc cũ) → cần thắt dây an toàn; giũ quần áo cho rớt nước; tra cán búa.
- **Định luật 2 Newton:** Gia tốc của một vật cùng hướng với lực tác dụng lên vật; độ lớn tỉ lệ thuận với độ lớn của lực và tỉ lệ nghịch với khối lượng:
  $$\vec{a} = \frac{\vec{F}}{m} \quad \Longleftrightarrow \quad \vec{F} = m\vec{a} \quad (1\,\text{N} = 1\,\text{kg}\cdot\text{m/s}^2)$$
- **Định luật 3 Newton:** Khi vật A tác dụng lên vật B một lực $\vec{F}_{AB}$, thì vật B cũng tác dụng lại vật A một lực $\vec{F}_{BA}$:
  $$\vec{F}_{AB} = -\vec{F}_{BA}$$
  - **Đặc điểm cặp lực – phản lực (Bẫy hay hỏi Đ–S 3c!):** Cùng phương, cùng độ lớn, ngược chiều, xuất hiện & mất đi đồng thời, **đặt lên HAI VẬT KHÁC NHAU** → **KHÔNG triệt tiêu nhau** (khác với hai lực cân bằng đặt lên cùng một vật!).

#### Ví dụ mẫu (TLN — Câu 3)
> **Bài:** Một lực không đổi $F = 12\,\text{N}$ tác dụng lên vật khối lượng $m = 4\,\text{kg}$ đang đứng yên trên mặt phẳng ngang không ma sát. Sau $3\,\text{s}$, tốc độ của vật bằng bao nhiêu ($\text{m/s}$)?
> **Giải:** $a = \frac{F}{m} = \frac{12}{4} = 3\,\text{m/s}^2 \Rightarrow v = v_0 + at = 0 + 3\cdot 3 = 9\,\text{m/s}$.

---

### 7. Trọng Lực Và Lực Căng Dây (5% — TN: C14 Biết, C15 Hiểu)

- **Trọng lực ($\vec{P}$):** Lực hấp dẫn giữa Trái Đất và vật.
  - Điểm đặt: tại **trọng tâm** của vật.
  - Phương thẳng đứng, chiều hướng về tâm Trái Đất.
  - Độ lớn (**trọng lượng**): $P = mg$ (đơn vị: $\text{N}$).
- **Phân biệt khối lượng ($m$) vs. trọng lượng ($P$):**
  - Khối lượng $m$ ($\text{kg}$) chỉ lượng chất / mức quán tính, **không đổi** ở mọi nơi (Trái Đất hay Mặt Trăng đều như nhau).
  - Trọng lượng $P$ ($\text{N}$) là độ lớn trọng lực, **thay đổi** theo vị trí vì $g$ thay đổi (lên Mặt Trăng $P$ giảm ~6 lần).
- **Lực căng dây ($\vec{T}$):** Xuất hiện khi dây bị kéo căng; phương **dọc theo dây**, chiều **hướng từ hai đầu dây vào giữa sợi dây** (luôn là lực kéo, không phải lực đẩy).

---

### 8. Lực Ma Sát (10% — TN: C16 Hiểu | Đ–S: Câu 3d Hiểu | TLN: Câu 4 Vận dụng)

- **3 loại lực ma sát:**
  - *Ma sát nghỉ:* Xuất hiện ở mặt tiếp xúc khi vật có xu hướng trượt nhưng vẫn đứng yên (giữ vật không trượt, giúp người đi bộ, xe lăn bánh).
  - *Ma sát trượt:* Xuất hiện khi vật trượt trên bề mặt vật khác, ngược chiều chuyển động trượt:
    $$F_{\text{mst}} = \mu_t N$$
    *(Trên mặt phẳng ngang không có lực kéo xiên: $N = P = mg \Rightarrow F_{\text{mst}} = \mu mg$.)*
  - *Ma sát lăn:* Xuất hiện khi vật lăn trên bề mặt, nhỏ hơn rất nhiều so với ma sát trượt (ứng dụng ổ bi).
- **Yếu tố ảnh hưởng đến $F_{\text{mst}}$ (Bẫy hay hỏi!):**
  - Phụ thuộc vào **bản chất và tình trạng hai bề mặt tiếp xúc** ($\mu_t$) và **độ lớn áp lực $N$**.
  - **KHÔNG phụ thuộc** vào diện tích tiếp xúc và tốc độ trượt của vật.
- **Ma sát có lợi, có hại & An toàn giao thông (Đ–S 3d):**
  - *Có lợi:* Đi lại, cầm nắm, phanh xe, truyền động dây đai. Đường ướt hoặc lốp mòn làm giảm $\mu$ → giảm lực ma sát → **tăng quãng đường phanh**, dễ trượt bánh.
  - *Có hại:* Mài mòn chi tiết máy, tỏa nhiệt hao phí → khắc phục bằng dầu nhớt bôi trơn, ổ bi.

#### Ví dụ mẫu (TLN — Câu 4)
> **Bài:** Kéo một thùng hàng khối lượng $m = 10\,\text{kg}$ trượt trên sàn ngang bằng lực kéo ngang $F_k = 45\,\text{N}$. Biết hệ số ma sát trượt $\mu = 0{,}25$, lấy $g = 10\,\text{m/s}^2$. Tính gia tốc của thùng hàng ($\text{m/s}^2$).
> **Giải:**
> - Áp lực trên mặt ngang: $N = P = mg = 10 \cdot 10 = 100\,\text{N}$.
> - Lực ma sát trượt: $F_{\text{ms}} = \mu N = 0{,}25 \cdot 100 = 25\,\text{N}$.
> - Theo định luật 2 Newton: $a = \frac{F_k - F_{\text{ms}}}{m} = \frac{45 - 25}{10} = 2\,\text{m/s}^2$.

---

## Checklist Rà Soát Nhanh Trước Khi Vào Phòng Thi
1. Đổi hết về hệ SI: $\text{km/h} \xrightarrow{\div 3{,}6} \text{m/s}$; $\text{cm} \xrightarrow{\div 100} \text{m}$; $\text{g} \xrightarrow{\div 1000} \text{kg}$.
2. Kiểm tra đề cho $g = 9{,}8\,\text{m/s}^2$ hay $g = 10\,\text{m/s}^2$.
3. Phần Trả lời ngắn: kiểm tra yêu cầu làm tròn (1 hay 2 chữ số thập phân) và đúng đơn vị đề hỏi.
4. Phần Đúng–Sai Câu 1, 2, 3: đọc kĩ bẫy chữ (*cùng vật / hai vật khác nhau*, *phụ thuộc khối lượng*, *diện tích tiếp xúc*, *$a < 0$ chưa chắc chậm dần*).
