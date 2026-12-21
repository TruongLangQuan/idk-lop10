---
title: "Ôn Tập Cuối Học Kì 1 — Toán 10 (Trọng Tâm & Nâng Cao)"
subject: "Toán 10 (GDPT 2018 — Kết Nối Tri Thức)"
exam: "Bản trọng tâm lí thuyết, công thức đơn giản & dạng nâng cao"
created: 2026-12-20
tags:
  - toan10
  - hk1
  - trong-tam
  - nang-cao
---

# Ôn Tập Cuối Học Kì 1 — Toán 10 (Trọng Tâm & Nâng Cao)

## CHƯƠNG 1. MỆNH ĐỀ — TẬP HỢP

### 1. Mệnh Đề
- **Mệnh đề** là câu khẳng định đúng hoặc sai rõ ràng (câu hỏi, câu cảm thán, mệnh lệnh hoặc câu chứa biến chưa biết giá trị **không phải** mệnh đề).
- **Mệnh đề phủ định ($\overline{P}$):**
  - Phủ định của **"với mọi $x$ thuộc $X$, $P(x)$ đúng"** là **"tồn tại $x$ thuộc $X$ để $P(x)$ sai"**.
  - Phủ định của **"tồn tại $x$ thuộc $X$ để $P(x)$ đúng"** là **"với mọi $x$ thuộc $X$, $P(x)$ sai"**.
  - Đổi dấu khi phủ định: `=` ↔ `≠`; `<` ↔ `≥`; `>` ↔ `≤`.
- **Mệnh đề kéo theo ($P \Rightarrow Q$):** Chỉ **sai** khi $P$ đúng và $Q$ sai.
  - $P$ là **điều kiện đủ** để có $Q$; $Q$ là **điều kiện cần** để có $P$.
- **Mệnh đề tương đương ($P \Leftrightarrow Q$):** Đúng khi $P$ và $Q$ cùng đúng hoặc cùng sai ("điều kiện cần và đủ").

### 2. Tập Hợp Và Các Phép Toán Trên Tập Hợp
- **Giao:** $A \cap B$ = các phần tử **thuộc cả $A$ và $B$**.
- **Hợp:** $A \cup B$ = các phần tử **thuộc $A$ hoặc thuộc $B$**.
- **Hiệu:** $A \setminus B$ = các phần tử **thuộc $A$ nhưng không thuộc $B$**.
- **Phần bù** (khi $A$ là tập con của $E$): phần bù của $A$ trong $E$ = $E \setminus A$.
- **Công thức đếm số phần tử (hay ra trả lời ngắn!):**
  $$n(A \cup B) = n(A) + n(B) - n(A \cap B)$$
- **Bẫy khoảng/đoạn trên trục số:** Khi lấy hiệu $(a; b] \setminus [c; d)$, đầu mút nào thuộc tập bị trừ thì đổi ngoặc vuông `[ ]` thành ngoặc tròn `( )`, đầu mút còn lại giữ nguyên.

#### Ví dụ mẫu (Tập hợp)
> **Bài:** Lớp 10A có $40$ học sinh, trong đó $25$ bạn thích Toán, $20$ bạn thích Lí và $5$ bạn không thích môn nào trong hai môn này. Hỏi có bao nhiêu bạn thích cả Toán và Lí?
> **Giải:** Số bạn thích ít nhất 1 môn: $40 - 5 = 35$.
> Số bạn thích cả Toán và Lí: $25 + 20 - 35 = 10$ (học sinh).

---

## CHƯƠNG 2. BẤT PHƯƠNG TRÌNH & HỆ BPT BẬC NHẤT HAI ẨN

- **Dạng tổng quát:** $ax + by < c$ (hoặc $\le, >, \ge$), trong đó $a$ và $b$ không cùng bằng $0$.
  - **Bẫy nhận diện:** BPT có $x^2$, $xy$, $\frac{1}{x}$, $\sqrt{x}$ **không phải** BPT bậc nhất hai ẩn.
- **Kiểm tra nghiệm $(x_0; y_0)$:** Thay trực tiếp $x = x_0, y = y_0$ vào từng BPT trong hệ — phải đúng với **TẤT CẢ** các BPT.
- **Xác định miền nghiệm:**
  1. Vẽ đường thẳng $d: ax + by = c$.
  2. Chọn điểm thử $M(x_0; y_0)$ không nằm trên $d$ (thường chọn $O(0; 0)$ nếu $c \ne 0$).
  3. Nếu $M$ thỏa BPT ⇒ nửa mặt phẳng chứa $M$ là miền nghiệm (gạch bỏ phần còn lại).
  4. Dấu `≤, ≥` thì **lấy cả đường thẳng $d$**; dấu `<, >` thì **không lấy đường thẳng $d$**.
- **Bài toán tìm giá trị lớn nhất / nhỏ nhất của $F(x; y) = Ax + By$:** Luôn đạt tại **một trong các đỉnh** của miền nghiệm đa giác.

---

## CHƯƠNG 3. HỆ THỨC LƯỢNG TRONG TAM GIÁC

### 1. Giá Trị Lượng Giác Của Góc Từ $0^\circ$ Đến $180^\circ$
- Hai góc **bù nhau** ($x$ và $180^\circ - x$):
  $$\sin(180^\circ - x) = \sin x \quad;\quad \cos(180^\circ - x) = -\cos x \quad;\quad \tan(180^\circ - x) = -\tan x$$
- Với góc tù ($90^\circ < x < 180^\circ$): $\sin x > 0$, còn $\cos x, \tan x, \cot x < 0$.
- Hệ thức cơ bản: $\sin^2 x + \cos^2 x = 1$; $\tan x \cdot \cot x = 1$.

### 2. Định Lí Côsin, Định Lí Sin & Diện Tích Tam Giác
Trong tam giác $ABC$ có các cạnh $a = BC, b = CA, c = AB$, bán kính đường tròn ngoại tiếp $R$, nội tiếp $r$, nửa chu vi $p = \frac{a+b+c}{2}$:

- **Định lí côsin:**
  $$a^2 = b^2 + c^2 - 2bc\cos A \quad \Rightarrow \quad \cos A = \frac{b^2 + c^2 - a^2}{2bc}$$
  *(Dùng khi biết **2 cạnh + góc xen giữa** để tìm cạnh thứ 3, hoặc biết **3 cạnh** để tìm góc!)*
- **Định lí sin:**
  $$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = 2R$$
  *(Dùng khi biết **1 cạnh + góc đối diện** để tìm cạnh/góc khác hoặc bán kính $R$!)*
- **5 công thức diện tích tam giác $ABC$:**
  $$S = \frac{1}{2}a h_a = \frac{1}{2}bc\sin A = \frac{abc}{4R} = pr = \sqrt{p(p-a)(p-b)(p-c)} \;\text{(Heron)}$$

#### Ví dụ mẫu (Định lí côsin & sin)
> **Bài:** Cho tam giác $ABC$ có $b = 8$, $c = 5$, $\widehat{A} = 60^\circ$. Tính cạnh $a$, diện tích $S$, chiều cao $h_a$ và bán kính ngoại tiếp $R$.
> **Giải:**
> 1. $a^2 = 8^2 + 5^2 - 2 \cdot 8 \cdot 5 \cdot \cos 60^\circ = 64 + 25 - 40 = 49 \Rightarrow a = 7$.
> 2. $S = \frac{1}{2}bc\sin A = \frac{1}{2} \cdot 8 \cdot 5 \cdot \frac{\sqrt{3}}{2} = 10\sqrt{3}$.
> 3. $h_a = \frac{2S}{a} = \frac{20\sqrt{3}}{7}$.
> 4. $R = \frac{a}{2\sin A} = \frac{7}{2 \cdot \frac{\sqrt{3}}{2}} = \frac{7\sqrt{3}}{3}$.

#### Ví dụ mẫu (Ứng dụng thực tế đo chiều cao)
> **Bài:** Từ hai vị trí $A, B$ cách nhau $50\,\text{m}$ trên mặt đất phẳng thẳng hàng với chân tháp $H$, người ta nhìn đỉnh tháp $C$ dưới góc nâng $\widehat{CAH} = 30^\circ$ và $\widehat{CBH} = 45^\circ$ ($B$ nằm giữa $A$ và $H$). Tính chiều cao tháp $h = CH$ (làm tròn đến hàng phần mười).
> **Giải:** Trong tam giác $ABC$: $\widehat{ACB} = 45^\circ - 30^\circ = 15^\circ$.
> Theo định lí sin: $\frac{BC}{\sin 30^\circ} = \frac{AB}{\sin 15^\circ} \Rightarrow BC = \frac{50 \cdot \sin 30^\circ}{\sin 15^\circ} \approx 96{,}59\,\text{m}$.
> Trong tam giác $CBH$ vuông tại $H$: $h = BC \cdot \sin 45^\circ \approx 96{,}59 \cdot \frac{\sqrt{2}}{2} \approx 68{,}3\,\text{m}$.

---

## CHƯƠNG 4. VECTƠ

### 1. Tổng, Hiệu Và Tích Một Số Với Vectơ
- **Quy tắc 3 điểm (cộng):** $\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$.
- **Quy tắc hiệu:** $\overrightarrow{OB} - \overrightarrow{OA} = \overrightarrow{AB}$ *(nhớ: điểm sau trừ điểm trước!)*.
- **Quy tắc hình bình hành:** Nếu $ABCD$ là hình bình hành thì $\overrightarrow{AB} + \overrightarrow{AD} = \overrightarrow{AC}$.
- **Trung điểm $I$ của $AB$:**
  $$\overrightarrow{IA} + \overrightarrow{IB} = \vec{0} \qquad;\qquad \overrightarrow{MA} + \overrightarrow{MB} = 2\overrightarrow{MI} \quad \text{(đúng với mọi điểm } M\text{)}$$
- **Trọng tâm $G$ của tam giác $ABC$:**
  $$\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0} \qquad;\qquad \overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} = 3\overrightarrow{MG} \quad \text{(đúng với mọi điểm } M\text{)}$$
- **Cùng phương / 3 điểm thẳng hàng:** $\vec{a}, \vec{b}$ ($\vec{b} \ne \vec{0}$) cùng phương khi có số thực $k$ sao cho $\vec{a} = k\vec{b}$. Ba điểm $A, B, C$ thẳng hàng khi $\overrightarrow{AB} = k\overrightarrow{AC}$.

### 2. Vectơ Trong Mặt Phẳng Tọa Độ $Oxy$
Cho $A(x_A; y_A)$, $B(x_B; y_B)$, $\vec{u} = (x_1; y_1)$, $\vec{v} = (x_2; y_2)$:
- $\overrightarrow{AB} = (x_B - x_A;\; y_B - y_A)$; độ dài $AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$.
- Trung điểm $I$ của $AB$: $I\left(\frac{x_A+x_B}{2};\; \frac{y_A+y_B}{2}\right)$.
- Trọng tâm $G$ của tam giác $ABC$: $G\left(\frac{x_A+x_B+x_C}{3};\; \frac{y_A+y_B+y_C}{3}\right)$.
- $\vec{u}$ và $\vec{v}$ cùng phương ⇔ $x_1 y_2 - x_2 y_1 = 0$.

### 3. Tích Vô Hướng Của Hai Vectơ
- **Định nghĩa hình học:**
  $$\vec{a} \cdot \vec{b} = |\vec{a}| \cdot |\vec{b}| \cdot \cos(\vec{a}, \vec{b})$$
  - **Bẫy cực hay sai:** Góc $(\overrightarrow{AB}, \overrightarrow{BC}) = 180^\circ - \widehat{B}$ (luôn đưa hai vectơ về **chung gốc** trước khi xác định góc!).
- **Công thức tọa độ:**
  $$\vec{u} \cdot \vec{v} = x_1 x_2 + y_1 y_2$$
  $$\vec{u} \perp \vec{v} \;\Leftrightarrow\; x_1 x_2 + y_1 y_2 = 0$$
  $$\cos(\vec{u}, \vec{v}) = \frac{x_1 x_2 + y_1 y_2}{\sqrt{x_1^2 + y_1^2} \cdot \sqrt{x_2^2 + y_2^2}}$$

#### Ví dụ mẫu (Vectơ tọa độ)
> **Bài:** Trong mặt phẳng $Oxy$, cho $A(1; 2)$, $B(4; 6)$, $C(5; -1)$.
> a) Chứng minh $A, B, C$ không thẳng hàng và tính $\cos\widehat{BAC}$.
> b) Tìm tọa độ điểm $D$ sao cho $ABCD$ là hình bình hành.
> **Giải:**
> - a) $\overrightarrow{AB} = (3; 4)$, $\overrightarrow{AC} = (4; -3)$. Vì $3 \cdot (-3) - 4 \cdot 4 = -25 \ne 0$ nên $A, B, C$ không thẳng hàng.
>   Tích vô hướng: $\overrightarrow{AB} \cdot \overrightarrow{AC} = 3 \cdot 4 + 4 \cdot (-3) = 0 \Rightarrow \cos\widehat{BAC} = 0$ (tam giác $ABC$ vuông tại $A$).
> - b) $ABCD$ là hình bình hành ⇔ $\overrightarrow{AB} = \overrightarrow{DC}$ ⇔ $5 - x_D = 3$ và $-1 - y_D = 4 \Rightarrow D(2; -5)$.

---

## CHƯƠNG 5. THỐNG KÊ

### 1. Số Gần Đúng Và Sai Số
- Số đúng $\bar{a}$, số gần đúng $a$, độ chính xác $d$:
  - **Sai số tuyệt đối** = $|\bar{a} - a| \le d$.
  - **Sai số tương đối** = $\frac{\text{sai số tuyệt đối}}{|a|} \le \frac{d}{|a|}$.
- **Quy tắc làm tròn theo độ chính xác $d$:** Nếu $d$ ở hàng nào thì làm tròn số $a$ đến **hàng cao hơn liền kề** (vd: $d = 0{,}002$ ở hàng phần nghìn → làm tròn đến hàng phần trăm; $d = 30$ ở hàng chục → làm tròn đến hàng trăm).

### 2. Các Số Đặc Trưng Đo Xu Thế Trung Tâm
Luôn **sắp xếp số liệu tăng dần** trước: $x_1 \le x_2 \le \dots \le x_n$:
- **Số trung bình ($\bar{x}$):** $\bar{x} = \frac{x_1 + x_2 + \dots + x_n}{n}$.
- **Trung vị ($M_e$):**
  - Nếu $n$ **lẻ**: lấy số **chính giữa** (vị trí $\frac{n+1}{2}$).
  - Nếu $n$ **chẵn**: lấy trung bình cộng **2 số chính giữa** (vị trí $\frac{n}{2}$ và $\frac{n}{2}+1$).
- **Tứ phân vị ($Q_1, Q_2, Q_3$):**
  - $Q_2 = M_e$.
  - $Q_1$ là trung vị của **nửa bên trái** $Q_2$ (nếu $n$ lẻ thì **không** tính $Q_2$).
  - $Q_3$ là trung vị của **nửa bên phải** $Q_2$ (nếu $n$ lẻ thì **không** tính $Q_2$).
- **Mốt ($M_o$):** Giá trị **xuất hiện nhiều lần nhất** (có thể có nhiều mốt).

### 3. Các Số Đặc Trưng Đo Độ Phân Tán
- **Khoảng biến thiên ($R$):** $R = \text{số lớn nhất} - \text{số nhỏ nhất}$.
- **Khoảng tứ phân vị ($K$):** $K = Q_3 - Q_1$.
- **Giá trị bất thường (ngoại lệ):**
  $$x > Q_3 + 1{,}5 \cdot (Q_3 - Q_1) \qquad \text{hoặc} \qquad x < Q_1 - 1{,}5 \cdot (Q_3 - Q_1)$$
- **Phương sai ($s^2$) và Độ lệch chuẩn ($s$):**
  $$s^2 = \frac{(x_1 - \bar{x})^2 + (x_2 - \bar{x})^2 + \dots + (x_n - \bar{x})^2}{n} = \frac{x_1^2 + x_2^2 + \dots + x_n^2}{n} - \bar{x}^2$$
  $$s = \sqrt{s^2}$$
  - **Ý nghĩa:** $s^2$ và $s$ càng nhỏ ⇒ số liệu càng ổn định, đồng đều hơn.
  - **Bẫy bấm máy Casio fx-580VN X:** Nhớ chọn **giá trị chia cho $n$** (dòng trên), **KHÔNG** chọn giá trị chia cho $n-1$ theo chương trình SGK KNTT 10!

#### Ví dụ mẫu (Độ phân tán & Giá trị bất thường)
> **Bài:** Điểm kiểm tra của 9 học sinh tổ 1 là: `6; 7; 8; 7; 8; 9; 7; 8; 2`.
> a) Tìm $Q_2, Q_1, Q_3$, khoảng tứ phân vị và xác định giá trị bất thường (nếu có).
> b) Tính $\bar{x}, s^2, s$ (làm tròn 2 chữ số thập phân).
> **Giải:**
> - Sắp xếp tăng dần ($n = 9$): `2; 6; 7; 7; 7; 8; 8; 8; 9`.
> - a) $Q_2 = 7$; $Q_1 = \frac{6+7}{2} = 6{,}5$; $Q_3 = \frac{8+8}{2} = 8$; khoảng tứ phân vị $= 8 - 6{,}5 = 1{,}5$.
>   - Ngưỡng: $Q_1 - 1{,}5 \cdot 1{,}5 = 4{,}25$; $Q_3 + 1{,}5 \cdot 1{,}5 = 10{,}25$. Vì $2 < 4{,}25$ nên **`2` là giá trị bất thường**.
> - b) $\bar{x} = \frac{62}{9} \approx 6{,}89$; $s^2 = \frac{460}{9} - \left(\frac{62}{9}\right)^2 = \frac{296}{81} \approx 3{,}65$; $s \approx 1{,}91$.

---

## PHẦN NÂNG CAO — DẠNG VẬN DỤNG CAO (TỰ LUẬN 9–10 ĐIỂM)

### 1. Vectơ Nâng Cao: Tìm Điểm Cố Định & Cực Trị Độ Dài
- **Quy tắc gom tổng vectơ về 1 điểm cố định $I$:** Cho các số $a, b, c$ có tổng $a + b + c \ne 0$. Tìm điểm cố định $I$ sao cho:
  $$a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}$$
  Khi đó, với **mọi điểm $M$**:
  $$\left|a\overrightarrow{MA} + b\overrightarrow{MB} + c\overrightarrow{MC}\right| = |a + b + c| \cdot MI$$
- **Tìm $M$ trên đường thẳng $d$ để biểu thức trên nhỏ nhất:**
  1. Tìm điểm cố định $I$ như trên.
  2. Giá trị nhỏ nhất xảy ra khi $MI$ ngắn nhất ⇔ **$M$ là hình chiếu vuông góc của $I$ lên đường thẳng $d$**.
- **Chứng minh 3 điểm thẳng hàng / phân tích vectơ:** Chọn 2 vectơ gốc cố định $\overrightarrow{AB}, \overrightarrow{AC}$ không cùng phương, viết 2 vectơ cần xét theo cặp này rồi so sánh tỉ lệ hệ số.
- **Mẹo hình chiếu trong tích vô hướng:** Nếu $H$ là chân đường vuông góc hạ từ $C$ xuống đường thẳng $AB$ thì:
  $$\overrightarrow{AB} \cdot \overrightarrow{AC} = \overrightarrow{AB} \cdot \overrightarrow{AH}$$

### 2. Hệ Thức Lượng Nâng Cao
- **Công thức độ dài đường trung tuyến:**
  $$m_a^2 = \frac{2(b^2 + c^2) - a^2}{4} \qquad;\qquad m_b^2 = \frac{2(c^2 + a^2) - b^2}{4} \qquad;\qquad m_c^2 = \frac{2(a^2 + b^2) - c^2}{4}$$
- **Nhận dạng tam giác nhọn / vuông / tù (khi $a$ là cạnh lớn nhất):**
  - $a^2 < b^2 + c^2$ ⇒ tam giác **nhọn**.
  - $a^2 = b^2 + c^2$ ⇒ tam giác **vuông tại $A$**.
  - $a^2 > b^2 + c^2$ ⇒ tam giác **tù tại $A$**.
- **Bài toán thực tế 2 tam giác chung cạnh:** Tính góc ở đỉnh bằng tính chất góc ngoài tam giác, dùng **định lí sin** tìm cạnh nghiêng rồi nhân $\sin$ góc nâng để ra chiều cao.

### 3. Thống Kê & BPT Nâng Cao
- **Khi thay đổi cả mẫu số liệu theo $y_i = k x_i + c$:**
  - Số trung bình và trung vị thay đổi theo cùng công thức (nếu $k > 0$): $\bar{y} = k\bar{x} + c$.
  - **Cộng thêm hằng số $c$:** độ phân tán **KHÔNG ĐỔI** (khoảng biến thiên, khoảng tứ phân vị và phương sai giữ nguyên).
  - **Nhân với hằng số $k$:** $s_y^2 = k^2 \cdot s_x^2$ và $s_y = |k| \cdot s_x$.
- **Bài toán tối ưu lợi nhuận / chi phí (Hệ BPT):**
  1. Đặt ẩn $x \ge 0, y \ge 0$ (ghi rõ đơn vị).
  2. Lập hệ BPT và hàm cần tìm GTLN/GTNN $F(x; y) = Ax + By$.
  3. Tìm tọa độ **các đỉnh** của miền nghiệm, thay vào $F$ rồi kết luận.

---

## Checklist Rà Soát Nhanh Trước Khi Nộp Bài
1. **Thống kê:** Luôn **sắp xếp số liệu tăng dần** trước khi tìm trung vị, tứ phân vị; trên máy tính chọn giá trị **chia cho $n$**.
2. **Vectơ:** Đưa về **chung gốc** khi tính góc hai vectơ; kiểm tra dấu `-` khi tính $\overrightarrow{AB} = B - A$.
3. **Hệ thức lượng:** Kiểm tra máy tính đang ở chế độ **độ (`D`)**, không phải Radian (`R`).
4. **Tập hợp & Sai số:** Chú ý ngoặc tròn/vuông khi lấy hiệu khoảng, và làm tròn lên hàng cao hơn liền kề của $d$.
