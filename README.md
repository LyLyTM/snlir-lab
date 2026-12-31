# snlir-lab

Kiểm toán số học chính xác (Fraction) abstract arXiv:2612.48983 —
"SNLIR: Can Repair Dependencies Guide Schedule Search in LLM-Assisted
GPU Programming?" (Jiang, Zhu, Yu, Swain, nộp 30/12/2026). Chỉ đọc
abstract chính thức; lab này không chạy SNLIR, generator hay
controller gốc. Thư viện chuẩn thuần Python.

## Số liệu trong abstract

SNLIR là biểu diễn trung gian ngôn ngữ tự nhiên có cấu trúc, tách gán
thử khỏi cam kết lâu dài; plugin mở lại lựa chọn theo bằng chứng và lan
truyền thay đổi tới nơi dùng. Trong sửa chữa kiểm soát, đổi 2 trong 32
module tiết kiệm 93% phát sinh mã nguồn. Nhưng ở graph attention,
SNLIR thua generator mã nguồn dùng cùng plugin 4,03 điểm phần trăm sau
mười đề xuất; 2,49 điểm quy cho các lịch đã thăm, 1,54 cho khâu chọn
giữa chúng. Trên 41.088 lần sửa có hướng của 896 lịch GPU, tập bị ảnh
hưởng thêm ít sức dự đoán ngoài các trường đang sửa. Controller xếp
hạng expected improvement trên mỗi đơn vị công sửa đạt lịch rendering
tốt nhất đã đo từ cả 64 điểm xuất phát — nhưng bản đồ phụ thuộc hoán vị
cũng vậy. Ở graph attention, expected improvement không giới hạn giảm
khoảng cách trung bình từ 6,28% xuống 3,78% trên 50 cặp xuất phát.

Abstract không nêu: số lần sửa kiểm soát và kích thước mã tuyệt đối sau
93%, điểm tuyệt đối hai phía của chênh 4,03 điểm, thước đo sức dự đoán
của tập bị ảnh hưởng, số đề xuất/chi phí controller cần ở mỗi điều
kiện, độ lệch/median/CI của chênh cặp 6,28→3,78%.

## Phát hiện chính

1. **93% tiết kiệm gần như đúng mức tỉ lệ đều.** Đổi 2/32 = 6,25%
   module; nếu emission tỉ lệ đều theo module thì tiết kiệm 93,75%.
   Con số in 93% nghĩa là phát sinh lại 7% — dư 0,75 điểm so với phần
   module đổi (1,12×, tương đương 2,24 module đều). Phần dư đó là toàn
   bộ lan truyền phụ thuộc đo được ở mức abstract, và nó nhỏ; nhưng số
   lần sửa kiểm soát, kích thước mã và độ lệch đều không in.
2. **Phân rã 4,03 = 2,49 + 1,54 khớp chính xác, nhưng không có nền.**
   Lịch đã thăm chiếm 61,8% khoảng thua, khâu chọn 38,2%. Điểm tuyệt
   đối hai phía không in: thua 4,03 điểm là 20,2% tương đối nếu nền
   20, chỉ 4,2% nếu nền 95. Quỹ đạo qua 10 đề xuất cũng không in.
3. **41.088/896 = 45,86 revision mỗi schedule, "ít sức dự đoán" không
   có thước đo.** Không AUC, R² hay delta nào trong abstract, nên
   khẳng định trung tâm — tập bị ảnh hưởng không giúp dự đoán — không
   định lượng được từ abstract.
4. **Controller chạm trần: bản đồ thật và hoán vị cùng 64/64.** Chênh
   quan sát đúng 0 trên thước đo thành công, nên bài kiểm tra không
   phân biệt được hai điều kiện; khác biệt nếu có nằm ở số đề xuất/chi
   phí tới đích, không in. 64/64 cũng chỉ chặn tỉ lệ hỏng thật ≲4,69%
   (Wilson dưới 94,3%), và "tốt nhất đã đo" không phải tối ưu toàn cục.
5. **EI giảm mean gap 2,50 điểm (39,8% tương đối) trên 50 cặp, không
   SD/CI.** Tổng chênh 125 điểm-cặp tương thích với 5 cặp cải thiện 25
   điểm và 45 cặp không đổi — median có thể bằng 0. Kiểm định t cặp
   chỉ có ý nghĩa 5% nếu SD chênh cặp dưới ~8,80 điểm; abstract không
   in SD nên không kiểm chứng được.
6. **Kết luận tách bạch của bài được số liệu abstract đỡ một nửa.**
   Phía sửa chữa có con số cụ thể (93%); phía tìm kiếm lịch, bằng
   chứng mạnh nhất là một kết quả âm (hoán vị cũng 64/64) và một mean
   không kèm phân bố — đúng tinh thần "phụ thuộc sửa chữa ≠ bằng chứng
   chi tiêu đánh giá GPU", nhưng độ lớn hiệu ứng tìm kiếm chưa ghim
   được từ abstract.

## Chạy

```bash
python3 -m unittest -v   # 16 test
python3 benchmark.py     # 6 bảng kiểm toán
```

## English summary

Exact-arithmetic (Fraction) audit of the arXiv:2612.48983 abstract
(SNLIR, repair dependencies vs GPU schedule search). Changing 2/32
modules saving 93% of emission is close to the uniform-share baseline
(93.75%), leaving only 0.75 points of measured dependency spread; the
4.03-point graph-attention deficit decomposes exactly into 2.49
(visited schedules, 61.8%) + 1.54 (selection, 38.2%) but ships with no
absolute scores; 41,088 revisions over 896 schedules (45.86 each)
support a "little predictive power" claim with no printed metric; the
controller reaching the best measured schedule from 64/64 starts is
matched by a permuted dependency map, so the test is at ceiling and
the observed difference is exactly zero; and the expected-improvement
mean-gap reduction 6.28% → 3.78% over 50 paired starts (2.50 points,
39.8% relative) has no SD/CI, remaining compatible with 5 pairs
carrying the entire gain. Stdlib-only Python, 16 tests.
