---
title: "Ôn Tập Cuối Học Kì 1 — Toán 10 (KNTT)"
subject: "Toán 10 (GDPT 2018 — Kết Nối Tri Thức)"
exam: "Kiểm tra cuối HK1 năm học 2026–2027 (7đ Trắc nghiệm + 3đ Tự luận)"
created: 2026-12-14
tags:
  - toan10
  - hk1
  - on-tap
---

# Ôn Tập Cuối Học Kì 1 — Toán 10 (KNTT)

## 0. Cấu Trúc Đề & Trọng Số Theo Ma Trận (10,0 Điểm)

| Dạng câu hỏi | Số câu | Điểm | Tỉ lệ | Phân bổ theo ma trận |
| :--- | :---: | :---: | :---: | :--- |
| **TN nhiều lựa chọn** | 12 câu (10 Biết, 2 Hiểu) | 3,0 đ (`0,25 đ/câu`) | 30% | Mệnh đề (1), Tập hợp (1), BPT (1), Hệ BPT (1 Hiểu), ĐL côsin/sin (1), Giải tam giác (1), Tổng-hiệu vectơ (1), Tích số-vectơ (1), Tích vô hướng (1 Biết + 1 Hiểu), Sai số (1), Độ phân tán (1) |
| **TN Đúng – Sai** | 2 câu (8 ý) | 2,0 đ (`1,0 đ/câu`) | 20% | **Câu 1:** Chương 4 Vectơ · **Câu 2:** Chương 5 Thống kê |
| **TN Trả lời ngắn** | 4 câu | 2,0 đ (`0,5 đ/câu`) | 20% | Tập hợp (1 Hiểu), Giải tam giác & ứng dụng thực tế (1 VD), Vectơ (1 Hiểu), Xu thế trung tâm (1 Hiểu) |
| **Tự luận** | 3 câu | 3,0 đ (`1,0 đ/câu`) | 30% | **Câu 1 (Hiểu):** Định lí côsin / định lí sin · **Câu 2 (VD):** Vectơ · **Câu 3 (VD):** Độ phân tán (Thống kê) |

> **Trọng số chương:** **Vectơ (35%)** > **Thống kê (25%)** > **Hệ thức lượng trong tam giác (20%)** > **Mệnh đề & Tập hợp (15%)** > **BPT & Hệ BPT bậc nhất hai ẩn (10%)**.

---

## CHƯƠNG 1. MỆNH ĐỀ — TẬP HỢP (15% — 2 TN Biết + 1 TLN Hiểu)

### 1. Mệnh Đề (TN: 1 Biết)
- **Mệnh đề** là câu khẳng định có tính đúng hoặc sai rõ ràng (câu hỏi, câu cảm thán, mệnh lệnh, hoặc mệnh đề chứa biến chưa gán giá trị **không phải** mệnh đề).
- **Mệnh đề phủ định ($\overline{P}$):**
  - Phủ định của "$\forall x \in X, P(x)$" là "$\exists x \in X, \overline{P(x)}$".
  - Phủ định của "$\exists x \in X, P(x)$" là "$\forall x \in X, \overline{P(x)}$".
  - Phủ định của dấu: `$=$` $\leftrightarrow$ `$\ne$`; `$<$ ` $\leftrightarrow$ `$\ge$`; `$>$` $\leftrightarrow$ `$\le$`.
- **Mệnh đề kéo theo ($P \Rightarrow Q$):** Chỉ **sai** khi $P$ đúng và $Q$ sai.
  - $P$ là **điều kiện đủ** để có $Q$; $Q$ là **điều kiện cần** để có $P$.
- **Mệnh đề tương đương ($P \Leftrightarrow Q$):** Đúng khi $P, Q$ cùng đúng hoặc cùng sai ("điều kiện cần và đủ").

### 2. Tập Hợp Và Các Phép Toán Trên Tập Hợp (TN: 1 Biết | TLN: 1 Hiểu)
- **Các phép toán:**
  - **Giao:** $A \cap B = \{x \mid x \in A \text{ và } x \in B\}$.
  - **Hợp:** $A \cup B = \{x \mid x \in A \text{ hoặc } x \in B\}$.
  - **Hiệu:** $A \setminus B = \{x \mid x \in A \text{ và } x \notin B\}$.
  - **Phần bù** (khi $A \subset E$): $C_E A = E \setminus A$.
- **Công thức đếm phần tử (hay ra TLN!):**
  $$n(A \cup B) = n(A) + n(B) - n(A \cap B)$$
- **Bẫy khoảng/đoạn trên trục số:**
  - Khi lấy hiệu $(a; b] \setminus [c; d)$: đầu mút nào thuộc tập bị trừ thì bỏ ngoặc vuông thành ngoặc tròn, đầu mút nào không thuộc tập bị trừ thì giữ nguyên.

#### Ví dụ mẫu (TLN — Tập hợp)
> **Bài:** Lớp 10A có $40$ học sinh, trong đó có $25$ bạn thích Toán, $20$ bạn thích Lí và $5$ bạn không thích môn nào trong hai môn này. Hỏi có bao nhiêu bạn thích cả Toán và Lí?
> **Giải:** Số bạn thích ít nhất 1 môn: $n(T \cup L) = 40 - 5 = 35$.
> $\Rightarrow n(T \cap L) = 25 + 20 - 35 = 10$ (học sinh).

---

## CHƯƠNG 2. BẤT PHƯƠNG TRÌNH & HỆ BPT BẬC NHẤT HAI ẨN (10% — 1 TN Biết + 1 TN Hiểu)

- **Dạng tổng quát:** $ax + by < c$ (hoặc $\le, >, \ge$) với $a, b$ không đồng thời bằng $0$.
  - **Bẫy nhận diện (TN Biết):** BPT có $x^2$, $xy$, $\frac{1}{x}$, $\sqrt{x}$ **không phải** BPT bậc nhất hai ẩn.
- **Kiểm tra nghiệm $(x_0; y_0)$:** Thay trực tiếp $x = x_0, y = y_0$ vào từng BPT trong hệ — phải thỏa mãn **TẤT CẢ** các BPT.
- **Xác định miền nghiệm (TN Hiểu):**
  1. Vẽ đường thẳng $d: ax + by = c$.
  2. Lấy điểm thử $M(x_0; y_0) \notin d$ (thường chọn $O(0; 0)$ nếu $c \ne 0$).
  3. Nếu $M$ thỏa BPT → nửa mặt phẳng chứa $M$ là miền nghiệm (gạch bỏ phần còn lại).
  4. Dấu `$\le, \ge$` thì **lấy cả bờ $d$**; dấu `$<, >$` thì **không lấy bờ $d$**.
- **Bài toán tối ưu tuyến tính $F(x; y) = Ax + By$:** Giá trị lớn nhất / nhỏ nhất đạt được tại **một trong các đỉnh** của miền nghiệm đa giác.

---

## CHƯƠNG 3. HỆ THỨC LƯỢNG TRONG TAM GIÁC (20% — 2 TN Biết + 1 TLN VD + 1 Tự luận Hiểu)

### 1. Giá Trị Lượng Giác Của Góc Từ $0^\circ$ Đến $180^\circ$
- Hai góc **bù nhau** ($\alpha$ và $180^\circ - \alpha$):
  $$\sin(180^\circ - \alpha) = \sin\alpha \quad;\quad \cos(180^\circ - \alpha) = -\cos\alpha \quad;\quad \tan(180^\circ - \alpha) = -\tan\alpha$$
- Với $90^\circ < \alpha < 180^\circ$ (góc tù): $\sin\alpha > 0$, còn $\cos\alpha, \tan\alpha, \cot\alpha < 0$.
- Hệ thức cơ bản: $\sin^2\alpha + \cos^2\alpha = 1$; $\tan\alpha \cdot \cot\alpha = 1$.

### 2. Định Lí Côsin, Định Lí Sin & Diện Tích Tam Giác (Trọng tâm Tự luận Hiểu & TLN VD!)
Trong $\triangle ABC$ có các cạnh $a = BC, b = CA, c = AB$, bán kính đường tròn ngoại tiếp $R$, nội tiếp $r$, nửa chu vi $p = \frac{a+b+c}{2}$:

- **Định lí côsin:**
  $$a^2 = b^2 + c^2 - 2bc\cos A \quad \Longrightarrow \quad \cos A = \frac{b^2 + c^2 - a^2}{2bc}$$
  *(Dùng khi biết **2 cạnh + góc xen giữa** để tìm cạnh thứ 3, hoặc biết **3 cạnh** để tìm góc!)*
- **Định lí sin:**
  $$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = 2R$$
  *(Dùng khi biết **1 cạnh + góc đối diện** để tìm cạnh/góc khác hoặc bán kính $R$!)*
- **5 công thức diện tích $\triangle ABC$:**
  $$S = \frac{1}{2}ah_a = \frac{1}{2}bc\sin A = \frac{abc}{4R} = pr = \sqrt{p(p-a)(p-b)(p-c)} \;\text{(Heron)}$$

#### Ví dụ mẫu (Tự luận Hiểu — Định lí côsin & sin)
> **Bài:** Cho $\triangle ABC$ có $b = 8$, $c = 5$, $\widehat{A} = 60^\circ$. Tính cạnh $a$, diện tích $S$, chiều cao $h_a$ và bán kính đường tròn ngoại tiếp $R$.
> **Giải:**
> 1. Định lí côsin: $a^2 = 8^2 + 5^2 - 2\cdot 8\cdot 5\cdot \cos 60^\circ = 64 + 25 - 40 = 49 \Rightarrow a = 7$.
> 2. Diện tích: $S = \frac{1}{2}bc\sin A = \frac{1}{2}\cdot 8\cdot 5\cdot \frac{\sqrt{3}}{2} = 10\sqrt{3}$.
> 3. Chiều cao: $h_a = \frac{2S}{a} = \frac{20\sqrt{3}}{7}$.
> 4. Bán kính ngoại tiếp: $R = \frac{a}{2\sin A} = \frac{7}{2\cdot \frac{\sqrt{3}}{2}} = \frac{7\sqrt{3}}{3}$.

#### Ví dụ mẫu (TLN Vận dụng — Ứng dụng thực tế đo chiều cao/khoảng cách)
> **Bài:** Từ hai vị trí $A, B$ cách nhau $50\,\text{m}$ trên mặt đất phẳng thẳng hàng với chân tháp $H$, người ta nhìn đỉnh tháp $C$ dưới góc nâng $\widehat{CAH} = 30^\circ$ và $\widehat{CBH} = 45^\circ$ ($B$ nằm giữa $A$ và $H$). Tính chiều cao tháp $h = CH$ (làm tròn đến hàng phần mười).
> **Giải:** Xét $\triangle ABC$: $\widehat{ACB} = 45^\circ - 30^\circ = 15^\circ$.
> Theo định lí sin: $\frac{BC}{\sin 30^\circ} = \frac{AB}{\sin 15^\circ} \Rightarrow BC = \frac{50 \cdot \sin 30^\circ}{\sin 15^\circ} \approx 96{,}59\,\text{m}$.
> Trong $\triangle CBH$ vuông tại $H$: $h = BC \cdot \sin 45^\circ \approx 96{,}59 \cdot \frac{\sqrt{2}}{2} \approx 68{,}3\,\text{m}$.

---

## CHƯƠNG 4. VECTƠ (35% — Trọng Tâm Lớn Nhất: 3 TN Biết + 1 TN Hiểu + 1 Đ–S + 1 TLN Hiểu + 1 Tự luận VD)

### 1. Tổng, Hiệu Và Tích Một Số Với Vectơ
- **Quy tắc 3 điểm (cộng):** $\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$.
- **Quy tắc hiệu:** $\overrightarrow{OB} - \overrightarrow{OA} = \overrightarrow{AB}$ *(nhớ: sau trừ trước!)*.
- **Quy tắc hình bình hành:** Nếu $ABCD$ là hình bình hành thì $\overrightarrow{AB} + \overrightarrow{AD} = \overrightarrow{AC}$.
- **Hệ thức trung điểm $I$ của $AB$:**
  $$\overrightarrow{IA} + \overrightarrow{IB} = \vec{0} \qquad;\qquad \overrightarrow{MA} + \overrightarrow{MB} = 2\overrightarrow{MI} \quad (\forall M)$$
- **Hệ thức trọng tâm $G$ của $\triangle ABC$:**
  $$\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0} \qquad;\qquad \overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} = 3\overrightarrow{MG} \quad (\forall M)$$
- **Điều kiện cùng phương / 3 điểm thẳng hàng:** $\vec{a}, \vec{b}$ ($\vec{b} \ne \vec{0}$) cùng phương $\iff \exists k \in \mathbb{R}: \vec{a} = k\vec{b}$. Ba điểm $A, B, C$ thẳng hàng $\iff \overrightarrow{AB} = k\overrightarrow{AC}$.

### 2. Vectơ Trong Mặt Phẳng Tọa Độ $Oxy$
Cho $A(x_A; y_A)$, $B(x_B; y_B)$, $\vec{u} = (x_1; y_1)$, $\vec{v} = (x_2; y_2)$:
- $\overrightarrow{AB} = (x_B - x_A;\; y_B - y_A)$; độ dài $AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$.
- Trung điểm $I$ của $AB$: $I\left(\frac{x_A+x_B}{2};\; \frac{y_A+y_B}{2}\right)$.
- Trọng tâm $G$ của $\triangle ABC$: $G\left(\frac{x_A+x_B+x_C}{3};\; \frac{y_A+y_B+y_C}{3}\right)$.
- $\vec{u} \parallel \vec{v}$ (cùng phương) $\iff x_1 y_2 - x_2 y_1 = 0$.

### 3. Tích Vô Hướng Của Hai Vectơ
- **Định nghĩa hình học:**
  $$\vec{a} \cdot \vec{b} = |\vec{a}|\cdot |\vec{b}|\cdot \cos(\vec{a}, \vec{b})$$
  - **Bẫy cực hay sai:** Góc $(\overrightarrow{AB}, \overrightarrow{BC}) = 180^\circ - \widehat{B}$ (phải đưa hai vectơ về **chung gốc** trước khi xác định góc!).
- **Biểu thức tọa độ:**
  $$\vec{u} \cdot \vec{v} = x_1 x_2 + y_1 y_2$$
  $$\vec{u} \perp \vec{v} \iff x_1 x_2 + y_1 y_2 = 0$$
  $$\cos(\vec{u}, \vec{v}) = \frac{x_1 x_2 + y_1 y_2}{\sqrt{x_1^2 + y_1^2}\cdot \sqrt{x_2^2 + y_2^2}}$$

#### Ví dụ mẫu (Tự luận Vận dụng — Vectơ)
> **Bài:** Trong mặt phẳng $Oxy$, cho $A(1; 2)$, $B(4; 6)$, $C(5; -1)$.
> a) Chứng minh $A, B, C$ không thẳng hàng và tính $\cos\widehat{BAC}$.
> b) Tìm tọa độ điểm $D$ sao cho $ABCD$ là hình bình hành.
> c) Tìm điểm $M \in Ox$ sao cho $\triangle MAB$ vuông tại $M$.
>
> **Giải:**
> - a) $\overrightarrow{AB} = (3; 4)$, $\overrightarrow{AC} = (4; -3)$. Vì $3\cdot(-3) - 4\cdot 4 = -25 \ne 0$ nên $A, B, C$ không thẳng hàng.
>   Tích vô hướng: $\overrightarrow{AB}\cdot\overrightarrow{AC} = 3\cdot 4 + 4\cdot(-3) = 0 \Rightarrow \cos\widehat{BAC} = 0$ ($\triangle ABC$ vuông tại $A$).
> - b) $ABCD$ là hình bình hành $\iff \overrightarrow{AB} = \overrightarrow{DC} \iff \begin{cases} 5 - x_D = 3 \\ -1 - y_D = 4 \end{cases} \Rightarrow D(2; -5)$.
> - c) $M(x; 0) \in Ox \Rightarrow \overrightarrow{MA} = (1-x; 2)$, $\overrightarrow{MB} = (4-x; 6)$.
>   $\triangle MAB$ vuông tại $M \iff \overrightarrow{MA}\cdot\overrightarrow{MB} = 0 \iff (1-x)(4-x) + 12 = 0 \iff x^2 - 5x + 16 = 0$ (vô nghiệm vì $\Delta = -39 < 0$, nên không tồn tại $M$ — trong đề thi sẽ cho số có nghiệm nguyên đẹp để giải ra $x$).

---

## CHƯƠNG 5. THỐNG KÊ (25% — 2 TN Biết + 1 Đ–S + 1 TLN Hiểu + 1 Tự luận VD)

### 1. Số Gần Đúng Và Sai Số (TN: 1 Biết)
- Số đúng $\bar{a}$, số gần đúng $a$:
  - **Sai số tuyệt đối:** $\Delta_a = |\bar{a} - a| \le d$ ($d$ là độ chính xác).
  - **Sai số tương đối:** $\delta_a = \frac{\Delta_a}{|a|} \le \frac{d}{|a|}$.
- **Quy tắc làm tròn theo độ chính xác $d$:** Nếu $d$ ở hàng nào thì làm tròn số $a$ đến **hàng cao hơn liền kề** (vd: $d = 0{,}002$ ở hàng phần nghìn → làm tròn đến hàng phần trăm; $d = 30$ ở hàng chục → làm tròn đến hàng trăm).

### 2. Các Số Đặc Trưng Đo Xu Thế Trung Tâm (Đ–S + TLN Hiểu)
Cho mẫu số liệu đã **sắp xếp không giảm**: $x_1 \le x_2 \le \dots \le x_n$:
- **Số trung bình ($\bar{x}$):** $\bar{x} = \frac{x_1 + x_2 + \dots + x_n}{n}$.
- **Trung vị ($M_e$):**
  - Nếu $n$ **lẻ**: $M_e = x_{\frac{n+1}{2}}$ (số chính giữa).
  - Nếu $n$ **chẵn**: $M_e = \frac{1}{2}\left(x_{\frac{n}{2}} + x_{\frac{n}{2}+1}\right)$.
  - *(Ưu điểm: ít bị ảnh hưởng bởi giá trị bất thường / ngoại lệ hơn $\bar{x}$.)*
- **Tứ phân vị ($Q_1, Q_2, Q_3$):**
  - $Q_2 = M_e$.
  - $Q_1$ là trung vị của **nửa số liệu bên trái** $Q_2$ (nếu $n$ lẻ thì **không** lấy $Q_2$).
  - $Q_3$ là trung vị của **nửa số liệu bên phải** $Q_2$ (nếu $n$ lẻ thì **không** lấy $Q_2$).
- **Mốt ($M_o$):** Giá trị có **tần số xuất hiện lớn nhất** (một mẫu có thể có nhiều mốt).

### 3. Các Số Đặc Trưng Đo Độ Phân Tán (TN: 1 Biết + Đ–S + Tự luận VD!)
- **Khoảng biến thiên ($R$):** $R = x_{\max} - x_{\min}$.
- **Khoảng tứ phân vị ($\Delta_Q$):** $\Delta_Q = Q_3 - Q_1$.
- **Giá trị bất thường (ngoại lệ — RẤT HAY HỎI TỰ LUẬN & Đ–S!):**
  $$x > Q_3 + 1{,}5\,\Delta_Q \qquad \text{hoặc} \qquad x < Q_1 - 1{,}5\,\Delta_Q$$
- **Phương sai ($s^2$) và Độ lệch chuẩn ($s$):**
  $$s^2 = \frac{1}{n}\sum_{i=1}^n (x_i - \bar{x})^2 = \left(\frac{1}{n}\sum_{i=1}^n x_i^2\right) - \bar{x}^2 \qquad;\qquad s = \sqrt{s^2}$$
  - **Ý nghĩa:** $s^2$ và $s$ càng nhỏ → số liệu càng tập trung (ổn định, đồng đều hơn).
  - **Bẫy bấm máy Casio fx-580VN X:** Nhớ chọn $\sigma^2 x$ / $\sigma x$ (chia cho $n$, **KHÔNG** chọn $s^2 x$ / $sx$ chia cho $n-1$ theo chương trình SGK KNTT 10!).

#### Ví dụ mẫu (Tự luận Vận dụng — Độ phân tán & Giá trị bất thường)
> **Bài:** Điểm kiểm tra của 9 học sinh tổ 1 là: `6; 7; 8; 7; 8; 9; 7; 8; 2`.
> a) Tìm trung vị $Q_2$, các tứ phân vị $Q_1, Q_3$, khoảng tứ phân vị $\Delta_Q$ và xác định giá trị bất thường (nếu có).
> b) Tính số trung bình $\bar{x}$, phương sai $s^2$ và độ lệch chuẩn $s$ (làm tròn 2 chữ số thập phân).
>
> **Giải:**
> - Sắp xếp tăng dần ($n = 9$): `2; 6; 7; 7; 7; 8; 8; 8; 9`.
> - a) $n = 9$ lẻ → $Q_2 = x_5 = 7$.
>   - Nửa trái (`2; 6; 7; 7`): $Q_1 = \frac{6+7}{2} = 6{,}5$.
>   - Nửa phải (`8; 8; 8; 9`): $Q_3 = \frac{8+8}{2} = 8$.
>   - Khoảng tứ phân vị: $\Delta_Q = 8 - 6{,}5 = 1{,}5$.
>   - Ngưỡng bất thường: $Q_1 - 1{,}5\Delta_Q = 6{,}5 - 2{,}25 = 4{,}25$; $Q_3 + 1{,}5\Delta_Q = 8 + 2{,}25 = 10{,}25$.
>   - Vì $2 < 4{,}25$ nên **`2` là giá trị bất thường**.
> - b) $\bar{x} = \frac{2+6+7\cdot 3+8\cdot 3+9}{9} = \frac{62}{9} \approx 6{,}89$.
>   - $s^2 = \frac{2^2+6^2+3\cdot 7^2+3\cdot 8^2+9^2}{9} - \left(\frac{62}{9}\right)^2 = \frac{460}{9} - \frac{3844}{81} = \frac{296}{81} \approx 3{,}65$.
>   - $s = \sqrt{\frac{296}{81}} \approx 1{,}91$.

---

## Checklist Rà Soát Nhanh Trước Khi Nộp Bài
1. **Thống kê:** Luôn **sắp xếp mẫu tăng dần** trước khi tìm $M_e, Q_1, Q_3$; dùng đúng $\sigma_x$ (chia $n$) trên máy tính.
2. **Vectơ:** Đưa về **chung gốc** khi tính góc hai vectơ; kiểm tra dấu `−` khi tính $\overrightarrow{AB} = B - A$.
3. **Hệ thức lượng:** Kiểm tra máy tính đang ở chế độ **Degree (`D`)**, không phải Radian (`R`).
4. **Tập hợp & Sai số:** Chú ý ngoặc tròn/vuông khi lấy hiệu khoảng, và quy tắc làm tròn sang hàng cao hơn liền kề của $d$.

---

# PHẦN B — ĐÁP ÁN & HƯỚNG DẪN GIẢI CHI TIẾT 8 ĐỀ ÔN TẬP HK1 (ĐỀ 1 → ĐỀ 8)

> Toàn bộ 8 đề dưới đây đã được tính kiểm tra số học, lượng giác (chế độ Degree) và thống kê (chia $n$ theo SGK KNTT 10).

---

## ĐỀ 1

- **Phần I (TN):** `1D` · `2A` · `3D` · `4A` · `5A` · `6D` · `7C` · `8C` · `9B` · `10B` · `11A` · `12B`
  - *Giải nhanh câu dễ nhầm:*
    - C3: $AC = 2R\sin B = 2\cdot 6\cdot \sin 30^\circ = 6$ (**D**).
    - C4: $\overrightarrow{BA}\cdot\overrightarrow{BC} = BA\cdot BC\cdot\cos 45^\circ = 5\cdot 5\sqrt{2}\cdot \frac{\sqrt{2}}{2} = 25$ (**A**).
    - C8: $AB^2 = 12 + 4 - 2\cdot 2\sqrt{3}\cdot 2\cdot\frac{\sqrt{3}}{2} = 4 \Rightarrow AB = 2$ (**C**).
    - C9: $d = 100$ (hàng trăm) → quy tròn $9981$ đến hàng nghìn → $10000$ (**B**).
- **Phần II (Đ–S):**
  - **Câu 1** (`3; 4; 4; 4; 5; 6; 7; 8; 9`, $n=9$): **a) Sai** ($\bar{x} = \frac{50}{9} \approx 5{,}56$), **b) Đúng** ($M_o = 4$), **c) Đúng** ($M_e = 5$), **d) Sai** ($Q_3 = \frac{7+8}{2} = 7{,}5$).
  - **Câu 2** ($AM$ trung tuyến, $D$ trung điểm $AM$): **a) Đúng** ($2\overrightarrow{DA} + \overrightarrow{DB} + \overrightarrow{DC} = 2\overrightarrow{DA} + 2\overrightarrow{DM} = \vec{0}$), **b) Sai** ($|\overrightarrow{AD}| = \frac{1}{2}|\overrightarrow{AM}|$), **c) Đúng** ($\overrightarrow{BC} = 2\overrightarrow{BM}$), **d) Đúng** ($\overrightarrow{AM} = \frac{1}{2}\overrightarrow{AB} + \frac{1}{2}\overrightarrow{AC}$).
- **Phần III (TLN):**
  - **Câu 1:** Số bạn tham gia ít nhất 1 tiết mục: $12 - 4 = 8 \Rightarrow$ số bạn hát $= 8 - 5 + 3 = \mathbf{6}$.
  - **Câu 2:** Nửa chu vi $p = \frac{30+26+28}{2} = 42 \Rightarrow S = \sqrt{42\cdot 12\cdot 16\cdot 14} = \mathbf{336}\,\text{m}^2$.
  - **Câu 3:** Số `2` xuất hiện 3 lần (nhiều nhất) $\Rightarrow M_o = \mathbf{2}$.
  - **Câu 4:** $2\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \overrightarrow{GA} + (\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}) = \overrightarrow{GA}$. Đường cao tam giác đều cạnh $10\sqrt{3}$ là $h = \frac{10\sqrt{3}\cdot\sqrt{3}}{2} = 15 \Rightarrow T = |\overrightarrow{GA}| = \frac{2}{3}\cdot 15 = 10 \Rightarrow T^3 = \mathbf{1000}$.
- **Tự luận:**
  - **Câu 1:** Vì $\widehat{AMB} = \widehat{ANB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) nên hình chiếu của $\overrightarrow{AM}$ lên $\overrightarrow{AB}$ là $\overrightarrow{AB}$... chính xác hơn: $\overrightarrow{AI}\cdot\overrightarrow{AM} = \overrightarrow{AI}\cdot(\overrightarrow{AB} + \overrightarrow{BM}) = \overrightarrow{AI}\cdot\overrightarrow{AB}$ (vì $\overrightarrow{AI} \perp \overrightarrow{BM}$). Tương tự $\overrightarrow{BI}\cdot\overrightarrow{BN} = \overrightarrow{BI}\cdot\overrightarrow{BA} = -\overrightarrow{BI}\cdot\overrightarrow{AB}$.
    Cộng lại: $\overrightarrow{AI}\cdot\overrightarrow{AM} + \overrightarrow{BI}\cdot\overrightarrow{BN} = (\overrightarrow{AI} - \overrightarrow{BI})\cdot\overrightarrow{AB} = \overrightarrow{AB}\cdot\overrightarrow{AB} = AB^2 = 50^2 = \mathbf{2500}$.
  - **Câu 2:** Sắp xếp ($n=8$): `150; 156; 160; 164; 168; 172; 176; 178`. Nửa phải `168; 172; 176; 178` $\Rightarrow Q_3 = \frac{172+176}{2} = \mathbf{174}\,\text{cm}$.
  - **Câu 3:** Gọi tháp canh là $O$, điểm cháy là $C$. Trong $\triangle OBC$: $\widehat{BOC} = 35^\circ$, $\widehat{OBC} = 125^\circ \Rightarrow \widehat{OCB} = 20^\circ$.
    Định lí sin: $BC = \frac{900\sin 35^\circ}{\sin 20^\circ} \approx 1509{,}32\,\text{m}$; $OC = \frac{900\sin 125^\circ}{\sin 20^\circ} \approx 2155{,}54\,\text{m}$.
    Định lí côsin trong $\triangle OAC$: $AC = \sqrt{1800^2 + 2155{,}54^2 - 2\cdot 1800\cdot 2155{,}54\cos 34^\circ} \approx 1205{,}43\,\text{m}$.
    Vì $AC < BC$ ($1205{,}43 < 1509{,}32$) nên **dẫn nước từ bồn chứa $A$ nhanh hơn**.

---

## ĐỀ 2

- **Phần I (TN):** `1A` · `2A` · `3D` · `4C` · `5A` · `6B` · `7B` · `8B` · `9C` · `10C` · `11B` · `12D`
  - *Lưu ý:* C5 cỡ mẫu $= 40+48+52+70+54+47+28+3 = 342$ (**A**). C8: $d=101$ (hàng trăm) → làm tròn hàng nghìn → $23748000$ (**B**). C10: $\overrightarrow{BA}\cdot\overrightarrow{AC} = -\overrightarrow{AB}\cdot\overrightarrow{AC} = -a^2\cos 60^\circ = -\frac{a^2}{2}$ (**C**).
- **Phần II (Đ–S):**
  - **Câu 1** (`4; 4; 5; 5; 6; 6; 6; 7; 8`, $n=9$): **a) Đúng** ($\bar{x} = \frac{51}{9} \approx 5{,}67$), **b) Sai** ($M_o = 6$), **c) Đúng** ($M_e = 6$), **d) Sai** ($Q_1 = \frac{4+5}{2} = 4{,}5$).
  - **Câu 2** ($\triangle ABC$ đều cạnh $a$, $IA = 2IB$ trên cạnh $AB$): **a) Sai** ($IA = 2IB \Rightarrow |\overrightarrow{IA}| = 2|\overrightarrow{IB}|$), **b) Sai** ($|\overrightarrow{AB}+\overrightarrow{AC}| = a\sqrt{3}$), **c) Sai** ($\overrightarrow{IB} = \frac{1}{3}\overrightarrow{AB}$ chỉ đúng nếu $I$ nằm giữa $A, B$ — kiểm tra chiều: từ $I$ đến $B$ cùng chiều $\overrightarrow{AB}$ và $IB = \frac{1}{3}AB \Rightarrow$ **Đúng**!), **d) Đúng** ($\overrightarrow{IC} = \overrightarrow{AC} - \overrightarrow{AI} = \overrightarrow{AC} - \frac{2}{3}\overrightarrow{AB}$).
- **Phần III (TLN):**
  - **Câu 1:** $\bar{x} = \frac{2\cdot 2 + 3\cdot 4 + 4\cdot 5 + 5\cdot 7 + 6\cdot 8 + 7\cdot 26 + 8\cdot 25 + 9\cdot 15 + 10\cdot 8}{100} = \mathbf{7{,}16}$.
  - **Câu 2:** $MN$ là đường trung bình $\triangle ABC \Rightarrow 2\overrightarrow{MN} = \overrightarrow{BA} = -\overrightarrow{AB}$.
    $\left|\frac{1}{2}\overrightarrow{BC} - 2\overrightarrow{MN}\right| = \left|\frac{1}{2}\overrightarrow{BC} + \overrightarrow{AB}\right| = \sqrt{1^2 + 2^2 + 2\cdot 1\cdot 2\cos 120^\circ} = \sqrt{3} \approx \mathbf{1{,}73}$.
  - **Câu 3:** $A \cap B = (-5; 2] \Rightarrow a = -5, b = 2 \Rightarrow T = (-5)^2 + 2^2 = \mathbf{29}$.
  - **Câu 4:** $\triangle ABD$ vuông tại $A$: $BD = \sqrt{15^2 + 20^2} = 25\,\text{m}$, $S_{ABD} = \frac{1}{2}\cdot 15\cdot 20 = 150\,\text{m}^2$.
    $\triangle BCD$ cạnh $25, 19, 10 \Rightarrow p = 27 \Rightarrow S_{BCD} = \sqrt{27\cdot 2\cdot 8\cdot 17} \approx 85{,}70\,\text{m}^2 \Rightarrow S \approx 150 + 85{,}70 \approx \mathbf{236}\,\text{m}^2$.
- **Tự luận:**
  - **Câu 1:** Sắp xếp ($n=10$): `12; 12; 13; 14; 15; 15; 16; 17; 18; 19` $\Rightarrow Q_1 = 13, Q_3 = 17 \Rightarrow \Delta_Q = \mathbf{4}$.
  - **Câu 2:** $\overrightarrow{BA}\cdot\overrightarrow{AM} = \overrightarrow{BA}\cdot\frac{1}{2}(\overrightarrow{AB}+\overrightarrow{AC}) = -\frac{1}{2}AB^2 + 0 = \mathbf{-\frac{a^2}{2}}$.
  - **Câu 3:** Định lí côsin: $AB = \sqrt{388^2 + 212^2 - 2\cdot 388\cdot 212\cos 82{,}4^\circ} \approx \mathbf{416{,}81}\,\text{m}$.

---

## ĐỀ 3

- **Phần I (TN):** `1A` · `2C` · `3A` · `4B` · `5C` · `6A` · `7D` (`0 + a = 0` sai vì $a \ne 0$) · `8A` ($\overrightarrow{IB} = \frac{3}{5}\overrightarrow{IA}$) · `9B` · `10D` (vô số điểm $M$ thuộc đường tròn tâm $G$, bán kính $1/3$) · `11A` ($d=1000$ → hàng chục nghìn → $460000$) · `12B`
  - *Ghi chú C6:* $\widehat{C} = 180^\circ - 68^\circ 12' - 34^\circ 44' = 77^\circ 04' \Rightarrow AC = \frac{117\sin 34^\circ 44'}{\sin 77^\circ 04'} \approx 68{,}4 \Rightarrow$ **A** (`68`).
- **Phần II (Đ–S):**
  - **Câu 1** ($n=20$): **a) Sai** ($\bar{x} = 7{,}85$), **b) Sai** ($M_e = \frac{x_{10}+x_{11}}{2} = \frac{7+8}{2} = 7{,}5$), **c) Đúng** ($M_o = 7$), **d) Đúng** ($Q_2 = 7{,}5$).
  - **Câu 2** ($\triangle ABC$ vuông tại $A$, $BC = a$, $MB = 3MC$): **a) Sai** (thiếu hệ số 2 trước $\overrightarrow{AC}$), **b) Đúng** ($\overrightarrow{BM} = \frac{3}{4}\overrightarrow{BC}$), **c) Sai** ($|\overrightarrow{AB}+\overrightarrow{AC}| = BC = a$), **d) Đúng** ($\overrightarrow{AM} = \frac{1}{4}\overrightarrow{AB} + \frac{3}{4}\overrightarrow{AC}$).
- **Phần III (TLN):**
  - **Câu 1:** $A = \{-2; -1; 0; 1; 2\}$, $B = \{-1; 0; 1\} \Rightarrow A \setminus B = \{-2; 2\} \Rightarrow T = (-2)^4 + 2^4 = \mathbf{32}$.
  - **Câu 2:** $n=10$ (`12; 12; 13; 14; 15; 15; 16; 17; 18; 19`) $\Rightarrow M_e = \mathbf{15}$.
  - **Câu 3:** Sau 3 giờ: $AB = 60\,\text{km}$, $AC = 90\,\text{km}$, $\widehat{A} = 60^\circ \Rightarrow BC = \sqrt{60^2 + 90^2 - 2\cdot 60\cdot 90\cos 60^\circ} \approx \mathbf{79{,}4}\,\text{km}$.
  - **Câu 4:** $\overrightarrow{AM} = \overrightarrow{AB} + \frac{1}{2}\overrightarrow{AD} \Rightarrow a = 1, b = \frac{1}{2} \Rightarrow a + b = \mathbf{1{,}5}$.
- **Tự luận:**
  - **Câu 1:** Sắp xếp ($n=9$): `2; 5; 6; 6; 7; 8; 8; 9; 9` $\Rightarrow Q_1 = 5{,}5, Q_3 = 8{,}5 \Rightarrow \Delta_Q = \mathbf{3}$.
  - **Câu 2:** $\widehat{ACB} = 65^\circ - 35^\circ = 30^\circ \Rightarrow BC = \frac{50\sin 35^\circ}{\sin 30^\circ} \approx 57{,}36\,\text{m} \Rightarrow h = BC\sin 65^\circ \approx \mathbf{52{,}0}\,\text{m}$.
  - **Câu 3:** Hình thang vuông tại $A, B$ (đường cao $AB = 2$): $\overrightarrow{AB}\cdot\overrightarrow{CD} = \overrightarrow{AB}\cdot(\overrightarrow{CB} + \overrightarrow{BA} + \overrightarrow{AD}) = 0 - AB^2 + 0 = -2^2 = \mathbf{-4}$.

---

## ĐỀ 4

- **Phần I (TN):** `1D` · `2D` · `3A` ($-x+2y<4$, thử $O(0;0)$ đúng) · `4D` (`9`) · `5C` ($60^\circ$) · `6D` ($\sqrt{3}$) · `7C` · `8C` ($-\frac{2}{3}\overrightarrow{AM}$) · `9A` · `10D` ($\cos\alpha = -\frac{1}{2} \Rightarrow 120^\circ$) · `11A` (`-0,436`) · `12A`
- **Phần II (Đ–S):**
  - **Câu 1** ($n=14$, đã sắp xếp): **a) Đúng**, **b) Đúng** ($Q_2 = \frac{5+6}{2} = 5{,}5$), **c) Sai** ($Q_1 = 4$), **d) Đúng** ($Q_3 = 7$).
  - **Câu 2** (Hình bình hành $ABCD$ tâm $O$): **a) Đúng**, **b) Sai** ($\overrightarrow{AC} = -2\overrightarrow{OA}$), **c) Đúng**, **d) Sai** (phải là $M$ thỏa $\overrightarrow{MA}+\overrightarrow{MC}+\overrightarrow{MD} = 3\overrightarrow{MG'}$).
- **Phần III (TLN):**
  - **Câu 1:** $S = 7{,}8 \cdot 25{,}6 = 199{,}68\,\text{m}^2$, sai số $\Delta_S \approx 7{,}8\cdot 0{,}04 + 25{,}6\cdot 0{,}02 = 0{,}824$ (hàng phần mười) → quy tròn hàng đơn vị $\Rightarrow \mathbf{200}\,\text{m}^2$.
  - **Câu 2:** $\overrightarrow{AA'}+\overrightarrow{BB'}+\overrightarrow{CC'} = 3\overrightarrow{GG'} \Rightarrow k = \mathbf{3}$.
  - **Câu 3:** $d = \sqrt{216^2 + 218^2 - 2\cdot 216\cdot 218\cos 30^\circ} \approx \mathbf{112}\,\text{m}$.
  - **Câu 4:** Tổng 30 điểm $= 195 \Rightarrow \bar{x} = \frac{195}{30} = \mathbf{6{,}5}$.
- **Tự luận:**
  - **Câu 1:** `9; 8; 15; 8; 20` ($n=5$): $\bar{x} = 12$; $s^2 = \mathbf{22{,}8}$; $s = \sqrt{22{,}8} \approx \mathbf{4{,}77}$.
  - **Câu 2:** $\widehat{B} = 30^\circ$, $\widehat{ACB} = 180^\circ - 60^\circ = 120^\circ \Rightarrow \widehat{CAB} = 30^\circ \Rightarrow \triangle ABC$ cân tại $C \Rightarrow AC = BC = 100\,\text{m} \Rightarrow h = AH = AC\cos 60^\circ = \mathbf{50}\,\text{m}$.
  - **Câu 3:** $|2\vec{a}-3\vec{b}|^2 = 9 \iff 4a^2 + 9b^2 - 12\vec{a}\cdot\vec{b} = 9 \iff 4 + 9 - 12\cos(\vec{a},\vec{b}) = 9 \Rightarrow \cos(\vec{a},\vec{b}) = \mathbf{\frac{1}{3}}$.

---

## ĐỀ 5

- **Phần I (TN):** `1D` (`[5;7)`) · `2B` (`(1;-1)`) · `3C` ($\sqrt{19}$) · `4B` ($60^\circ$) · `5B` ($B$ là trung điểm $AP$) · `6A` ($0$) · `7A` ($|a| = \frac{\sqrt{3}}{2\cdot\frac{\sqrt{3}}{2}} = 1$) · `8B` (`12,46`) · `9C` · `10D` (`9`) · `11A` ($\vec{0}$) · `12D` (`D(-1;-1)`)
- **Phần II (Đ–S):**
  - **Câu 1** (`1; 3; 3; 5; 6; 6; 7; 10`, $n=8$): **a) Sai** ($\bar{x} = 5{,}125$), **b) Đúng** ($Q_2 = 5{,}5$), **c) Đúng** ($Q_1 = 3$), **d) Sai** ($M_o \in \{3; 6\}$).
  - **Câu 2:** **a) Đúng**, **b) Đúng** (nếu $B$ nằm giữa $A, C$: $\overrightarrow{AC} = 2\overrightarrow{BC} \iff \overrightarrow{AB} = \overrightarrow{BC}$), **c) Đúng** ($\overrightarrow{AB}+\overrightarrow{AD} = \overrightarrow{AC} \Rightarrow \overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD} = 2\overrightarrow{AC}$), **d) Sai** ($\overrightarrow{AM} = \frac{1}{4}\overrightarrow{AB} + \frac{3}{4}\overrightarrow{AC}$).
- **Phần III (TLN):**
  - **Câu 1:** $x^2 + 1 \le 2 \iff x^2 \le 1 \Rightarrow B = \{-1; 0; 1\}$ (3 phần tử) → số tập con 2 phần tử $= C_3^2 = \mathbf{3}$.
  - **Câu 2:** 30 điểm, sắp xếp tăng dần $\Rightarrow M_e = \frac{x_{15}+x_{16}}{2} = \frac{59+60}{2} = \mathbf{59{,}5}$.
  - **Câu 3:** Đường kính $2R = \frac{BC}{\sin A} = \frac{28{,}5}{\sin 120^\circ} \approx \mathbf{33}\,\text{cm}$.
  - **Câu 4:** $\overrightarrow{AM} = \frac{1}{4}\overrightarrow{AB} + \frac{3}{4}\overrightarrow{AC} \Rightarrow a + b = \mathbf{1}$.
- **Tự luận:**
  - **Câu 1:** Sắp xếp ($n=9$): `7; 8; 11; 13; 15; 18; 19; 20; 22` $\Rightarrow Q_1 = 9{,}5, Q_3 = 19{,}5 \Rightarrow \Delta_Q = \mathbf{10}$.
  - **Câu 2:** Hình thoi $ABCD$ cạnh 1, $\widehat{ABD} = 60^\circ \Rightarrow \triangle ABD$ đều, $BD = 1$, $AC = \sqrt{3}$, $AO = \frac{\sqrt{3}}{2}$, $AC \perp BD$. Từ $2\overrightarrow{IC}+\overrightarrow{ID}=\vec{0} \Rightarrow \overrightarrow{BI} = \frac{2}{3}\overrightarrow{BC} + \frac{1}{3}\overrightarrow{BD}$.
    $\overrightarrow{AO}\cdot\overrightarrow{BI} = \frac{2}{3}\overrightarrow{AO}\cdot\overrightarrow{BC} + 0 = \frac{2}{3}\cdot\frac{1}{2}\overrightarrow{AC}\cdot(\overrightarrow{BO}+\overrightarrow{OC}) = \frac{1}{3}\cdot\frac{1}{2}AC^2 = \frac{1}{6}\cdot 3 = \mathbf{\frac{1}{2}}$.
  - **Câu 3:** $\triangle ABC$ cân tại $A$, $AB = AC = 24$, $\widehat{B} = 30^\circ \Rightarrow \widehat{A} = 120^\circ \Rightarrow S = \frac{1}{2}\cdot 24^2\sin 120^\circ = 144\sqrt{3} \approx \mathbf{249{,}42}\,\text{cm}^2$.

---

## ĐỀ 6

- **Phần I (TN):** `1D` (`[5;7)`) · `2B` (`(1;-1)`) · `3C` ($4\sqrt{3}$) · `4C` ($30^\circ$) · `5B` ($\vec{0}$) · `6B` · `7B` ($\frac{1}{2}$) · `8B` ($|a| = \frac{\sqrt{3}}{1\cdot\frac{\sqrt{3}}{2}} = 2$) · `9D` (`12,5`) · `10C` · `11D` · `12D` ($2-3=-1<0$)
- **Phần II (Đ–S):**
  - **Câu 1** (`3; 4; 4; 4; 5; 6; 7; 8; 9`, $n=9$): **a) Sai** ($\approx 5{,}56$), **b) Sai** ($M_o = 4$), **c) Sai** ($M_e = 5$), **d) Sai** ($Q_3 = 7{,}5$).
  - **Câu 2** ($M, N$ trung điểm $AB, CD$): **a) Đúng**, **b) Đúng**, **c) Sai**, **d) Đúng** ($2\overrightarrow{MN} = \overrightarrow{AC}+\overrightarrow{BD}$).
- **Phần III (TLN):**
  - **Câu 1:** Tham gia ít nhất 1 tiết mục: $45 - 4 = 41 \Rightarrow$ hát $= 41 - 35 + 10 = \mathbf{16}$.
  - **Câu 2:** Giống Đề 5 Câu 2 $\Rightarrow M_e = \mathbf{59{,}5}$.
  - **Câu 3:** $\widehat{B} = 180^\circ - 59{,}95^\circ - 82{,}15^\circ = 37{,}9^\circ \Rightarrow AB = \frac{25\sin 82{,}15^\circ}{\sin 37{,}9^\circ} \approx \mathbf{40}\,\text{m}$.
  - **Câu 4:** $\overrightarrow{AM} = \frac{1}{3}\overrightarrow{AB} + \frac{2}{3}\overrightarrow{AC} \Rightarrow a + b = \mathbf{1}$.
- **Tự luận:**
  - **Câu 1:** Sắp xếp ($n=10$): `7; 9; 9; 10; 10; 10; 11; 12; 12; 14` $\Rightarrow Q_1 = 9, Q_3 = 12 \Rightarrow \Delta_Q = \mathbf{3}$.
  - **Câu 2:** $S = \frac{1}{2}\cdot 90^2\sin 35^\circ \approx \mathbf{2323}\,\text{cm}^2$.
  - **Câu 3:** Giống Đề 4 TL Câu 1: $\bar{x} = 12$, $s^2 = \mathbf{22{,}8}$, $s \approx \mathbf{4{,}77}$.

---

## ĐỀ 7

- **Phần I (TN):** `1A` · `2C` (`(0;8)`) · `3A` (`2(1)-3(-2)=8>5`) · `4D` (không lấy biên, thử $(0;0)$ nằm trong miền trắng: $0 < 0$ sai ở D! Kiểm tra lại hình: đường đi qua $(-2;0)$ và $(0;2/3)$ là $x-3y=-2$, đường qua $(2;1)$ và $(0;0)$ là $x-2y=0$; miền không tô đậm nằm trên $x-2y=0$ nên $x-2y<0$ và trên $x+3y=-2$ nên $x+3y>-2$ → **D**!) · `5B` · `6D`? (Kiểm tra C6: $S = \frac{1}{2}ab\sin C$, D ghi $\cos C$ là **sai** → **D**!) · `7A` · `8A` (`Hình 3`: $P$ nằm ngoài về phía $M$, $MN = 3MP$) · `9C` · `10A` ($AB=1, AC=\sqrt{2} \Rightarrow 1\cdot\sqrt{2}\cdot\frac{\sqrt{2}}{2} = 1$) · `11C` ($d=30$ hàng chục → làm tròn hàng trăm → $1900$) · `12D` (Số trung vị)
- **Phần II (Đ–S):**
  - **Câu 1** (`5; 6; 6; 7; 7; 8; 8; 9; 10`, $n=9$): **a) Đúng** ($R=5$), **b) Đúng** ($Q_2=7$), **c) Sai** ($Q_1=6, Q_3=8{,}5 \Rightarrow \Delta_Q=2{,}5$), **d) Đúng** ($\bar{x} \approx 7{,}33$).
  - **Câu 2** ($G$ trọng tâm $\triangle ABC$, $N$ trung điểm $AC$): **a) Đúng** ($\overrightarrow{BG}=2\overrightarrow{GN}$), **b) Sai** ($\overrightarrow{GA}+\overrightarrow{GC}=2\overrightarrow{GN}$), **c) Sai** ($\overrightarrow{GA}+\overrightarrow{GB}=-\overrightarrow{GC}$), **d) Sai** ($\overrightarrow{BG}=\frac{1}{3}\overrightarrow{BA}+\frac{1}{3}\overrightarrow{BC}$).
- **Phần III (TLN):**
  - **Câu 1:** Thích ít nhất 1 môn: $25 + 20 - 12 = 33 \Rightarrow$ không thích cả hai $= 45 - 33 = \mathbf{12}$.
  - **Câu 2:** $\widehat{C} = 180^\circ - 30^\circ - 40^\circ = 110^\circ \Rightarrow AC = \frac{100\sin 40^\circ}{\sin 110^\circ} \approx 68{,}40\,\text{m} \Rightarrow CH = AC\sin 30^\circ \approx \mathbf{34{,}2}\,\text{m}$.
  - **Câu 3:** $\overrightarrow{BI} = \frac{1}{2}(\overrightarrow{BA}+\overrightarrow{BM}) = \frac{1}{2}\overrightarrow{BA} + \frac{1}{4}\overrightarrow{BC} \Rightarrow x = \frac{1}{2}, y = \frac{1}{4} \Rightarrow P = 4\left(\frac{1}{2}\right) + 2\left(\frac{1}{4}\right) = \mathbf{2{,}5}$.
  - **Câu 4:** Sắp xếp ($n=10$): `20; 21; 22; 22; 23; 23; 24; 24; 25; 26` $\Rightarrow M_e = \mathbf{23}$.
- **Tự luận:**
  - **Câu 1:** $AB = 20\,\text{m}$; $\widehat{KAB} = 90^\circ + 35^\circ = 125^\circ$, $\widehat{KBA} = 90^\circ - 75^\circ = 15^\circ \Rightarrow \widehat{AKB} = 40^\circ$.
    Định lí sin: $KB = \frac{20\sin 125^\circ}{\sin 40^\circ} \approx 25{,}49\,\text{m}$. Độ cao diều so với mặt đất: $1{,}5 + KB\sin 75^\circ \approx \mathbf{26}\,\text{m}$.
  - **Câu 2:** Vật đứng yên $\iff \overrightarrow{F_3} = -(\overrightarrow{F_1}+\overrightarrow{F_2}) \Rightarrow F_3 = \sqrt{25^2 + 25^2 + 2\cdot 25\cdot 25\cos 60^\circ} = \mathbf{25\sqrt{3}}\,\text{N} \approx 43{,}3\,\text{N}$.
  - **Câu 3:** `4; 5; 6; 7; 7; 8; 9; 10` ($n=8$): $Q_1 = 5{,}5$, $Q_3 = 8{,}5 \Rightarrow \Delta_Q = \mathbf{3}$; $\bar{x} = 7$, $s^2 = \mathbf{3{,}5}$.

---

## ĐỀ 8

- **Phần I (TN):** `1C` (`M(0;-1)`) · `2A` (`I(1;9)`) · `3C` · `4B` ($f(\sqrt{17})+f(-3) = 4 + 8 = 12$) · `5A` ($0+0<0$ sai) · `6A` · `7B` (`3`) · `8B` ($|\overrightarrow{CA}-\overrightarrow{MC}| = |\overrightarrow{CA}+\overrightarrow{CM}| = \frac{a\sqrt{7}}{2}$) · `9B` (parabol úp đỉnh $I(2;3)$: $y=-x^2+4x-1$) · `10B` ($4a\cdot 4a\cdot\frac{1}{2} = 8a^2$) · `11C` ($3\cdot\cos 120^\circ = -\frac{3}{2}$) · `12A` ($d=0{,}001$ hàng phần nghìn → hàng phần trăm → `0,01`)
- **Phần II (Đ–S):**
  - **Câu 1** (Hình thang $ABCD$ vuông tại $A, B$; $AD=a, BC=3a, AB=2a$):
    - **a) Sai** ($\overrightarrow{AB}\cdot\overrightarrow{BD} = \overrightarrow{AB}\cdot(\overrightarrow{BA}+\overrightarrow{AD}) = -AB^2 = -4a^2$).
    - **b) Sai** ($\overrightarrow{BC}\cdot\overrightarrow{BD} = \overrightarrow{BC}\cdot(\overrightarrow{BA}+\overrightarrow{AD}) = 3a\cdot a = 3a^2$).
    - **c) Sai** ($\overrightarrow{AC}\cdot\overrightarrow{BD} = (\overrightarrow{AB}+\overrightarrow{BC})\cdot(\overrightarrow{BA}+\overrightarrow{AD}) = -4a^2 + 3a^2 = -a^2$).
    - **d) Đúng** ($\overrightarrow{IJ} = \frac{1}{2}(\overrightarrow{AD}+\overrightarrow{BC}) \Rightarrow \overrightarrow{AC}\cdot\overrightarrow{IJ} = \overrightarrow{BC}\cdot\frac{1}{2}(\overrightarrow{AD}+\overrightarrow{BC}) = 3a\cdot 2a = 6a^2$).
  - **Câu 2:** *(Thiếu bảng tần số trong bản in gốc của đề, ôn theo quy tắc chuẩn tìm $M_o, \bar{x}, \Delta_Q, R$ ở Phần A.)*
- **Phần III (TLN):**
  - **Câu 1:** $A \cup B = [-3; 7]$ → số nguyên từ $-3$ đến $7$: $7 - (-3) + 1 = \mathbf{11}$.
  - **Câu 2:** $\widehat{B_1DA_1} = 49^\circ - 35^\circ = 14^\circ \Rightarrow DA_1 = \frac{12\sin 35^\circ}{\sin 14^\circ} \approx 28{,}45\,\text{m} \Rightarrow CD = 1{,}3 + DA_1\sin 49^\circ \approx \mathbf{22{,}8}\,\text{m}$.
  - **Câu 3:** $\overrightarrow{AE} = \overrightarrow{AB} + \frac{1}{3}\overrightarrow{AD}$; $\overrightarrow{AF} = \frac{3}{4}\overrightarrow{AB} + \frac{1}{4}\overrightarrow{AD} = \frac{3}{4}\overrightarrow{AE} \Rightarrow \overrightarrow{AE} = \frac{4}{3}\overrightarrow{AF} \Rightarrow k = \mathbf{\frac{4}{3}} \approx 1{,}33$.
  - **Câu 4:** $\bar{x} = \frac{7{,}2 + 8 + 7{,}6 + 8{,}4 + 7{,}8}{5} = \mathbf{7{,}8}$.
- **Tự luận:**
  - **Câu 1:** $\widehat{ADB} = 70^\circ - 50^\circ = 20^\circ \Rightarrow DB = \frac{154\sin 50^\circ}{\sin 20^\circ} \approx 344{,}92\,\text{m} \Rightarrow h = DB\sin 70^\circ \approx \mathbf{324}\,\text{m}$.
  - **Câu 2:** $\overrightarrow{AM} = \frac{1}{3}\overrightarrow{AB} + \frac{2}{3}\overrightarrow{AC}$; $\overrightarrow{BN} = \overrightarrow{AN} - \overrightarrow{AB} = \mathbf{-\overrightarrow{AB} + \frac{2}{3}\overrightarrow{AC}}$.
  - **Câu 3:** `6; 7; 8; 8; 9; 9; 10; 15` ($n=8$): $\bar{x} = 9$; $Q_1 = 7{,}5, Q_3 = 9{,}5 \Rightarrow \Delta_Q = \mathbf{2}$; $s^2 = \mathbf{6{,}5}$.
