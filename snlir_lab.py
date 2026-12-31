"""Kiểm toán số học chính xác (Fraction) abstract arXiv:2612.48983.

"SNLIR: Can Repair Dependencies Guide Schedule Search in LLM-Assisted
GPU Programming?" (Jiang, Zhu, Yu, Swain, nộp 30/12/2026). Chỉ dùng số
in trong abstract chính thức; không chạy SNLIR/generator/controller
gốc. Thư viện chuẩn thuần.
"""
from fractions import Fraction as F
import math

# --- Số liệu in trong abstract ---
MODULES_CHANGED = 2
MODULES_TOTAL = 32
EMISSION_SAVED = F(93, 100)          # tiết kiệm 93% source emission
TRAIL_TOTAL = F(403, 100)            # thua 4.03 điểm phần trăm, graph attention
TRAIL_VISITED = F(249, 100)          # 2.49 điểm: lịch đã thăm
TRAIL_SELECTION = F(154, 100)        # 1.54 điểm: khâu chọn
PROPOSALS = 10                       # sau mười đề xuất
REVISIONS = 41088                    # directed revisions
SCHEDULES = 896                      # GPU schedules
STARTS = 64                          # điểm xuất phát controller (rendering)
PAIRED_STARTS = 50                   # cặp xuất phát, graph attention EI
GAP_BEFORE = F(628, 100)             # mean gap 6.28%
GAP_AFTER = F(378, 100)              # -> 3.78%


def emission_arithmetic():
    """Đổi 2/32 module, tiết kiệm 93% emission.

    Nếu emission tỉ lệ đều theo module, đổi 2/32 = 6,25% module thì
    phát sinh lại 6,25% và tiết kiệm 93,75%. Con số in 93% (phát sinh
    7%) cao hơn mức tỉ lệ đều 0,75 điểm, tức tương đương 2,24 module
    đều — phần dư có thể là lan truyền phụ thuộc hoặc module không
    đều, abstract không tách. Số lần sửa kiểm soát, kích thước mã
    tuyệt đối và độ lệch đều không in.
    """
    changed_share = F(MODULES_CHANGED, MODULES_TOTAL)
    emitted = 1 - EMISSION_SAVED
    return {
        "changed_share": changed_share,                    # 1/16
        "emitted_share": emitted,                          # 7/100
        "uniform_saving": 1 - changed_share,               # 15/16 = 93,75%
        "excess_emitted_pt": (emitted - changed_share) * 100,   # 0,75 điểm
        "emitted_over_changed": emitted / changed_share,   # 1,12x
        "equivalent_uniform_modules": emitted * MODULES_TOTAL,   # 2,24
    }


def trail_decomposition():
    """Thua 4,03 điểm sau 10 đề xuất = 2,49 (lịch đã thăm) + 1,54 (chọn).

    Phân rã cộng khớp chính xác tới 0,01 điểm. Nhưng điểm tuyệt đối hai
    phía không in nên mức thua tương đối không dựng được, và quỹ đạo
    theo từng đề xuất (thua từ đầu hay thua dần) cũng không in.
    """
    return {
        "sum": TRAIL_VISITED + TRAIL_SELECTION,            # 4,03
        "visited_share": TRAIL_VISITED / TRAIL_TOTAL,      # ~61,8%
        "selection_share": TRAIL_SELECTION / TRAIL_TOTAL,  # ~38,2%
        "per_proposal_avg": TRAIL_TOTAL / PROPOSALS,       # 0,403 điểm
    }


def trail_relative_readings(bases=(20, 50, 80, 95)):
    """4,03 điểm là bao nhiêu % tương đối tùy điểm nền không in."""
    return {b: TRAIL_TOTAL / b for b in bases}


def revision_census():
    """41.088 directed revisions trên 896 schedule.

    Trung bình 45,857 revision/schedule. Abstract nói tập bị ảnh hưởng
    'thêm ít sức dự đoán' ngoài các trường đang sửa, nhưng không in
    thước đo dự đoán nào (AUC, R^2, delta) nên 'ít' không định lượng
    được từ abstract.
    """
    return {
        "revisions_per_schedule": F(REVISIONS, SCHEDULES),  # 321/7
        "schedules_per_revision": F(SCHEDULES, REVISIONS),
        "predictive_metrics_printed": 0,
    }


def controller_ceiling():
    """Controller đạt lịch rendering tốt nhất đã đo từ cả 64/64 điểm xuất
    phát — nhưng bản đồ phụ thuộc hoán vị cũng vậy.

    Chênh lệch quan sát được giữa bản đồ thật và hoán vị là đúng 0 trên
    thước đo này: bài kiểm tra chạm trần, không phân biệt được hai điều
    kiện. 64/64 vẫn chỉ chặn tỉ lệ hỏng thật ≲4,69% (rule of three),
    Wilson dưới 94,3%. 'Tốt nhất đã đo' không phải tối ưu toàn cục, và
    số đề xuất/chi phí để tới đích ở mỗi điều kiện không in — nơi khác
    biệt có thể nằm.
    """
    return {
        "starts": STARTS,
        "true_map_success": F(STARTS, STARTS),
        "permuted_map_success": F(STARTS, STARTS),
        "observed_difference": F(0),
        "rule_of_three_failure_upper": F(3, STARTS),
    }


def ei_gap_arithmetic():
    """Expected improvement không giới hạn: mean gap 6,28% -> 3,78% trên
    50 cặp xuất phát (graph attention).

    Giảm 2,50 điểm = 39,8% tương đối. Tổng chênh 125 điểm-cặp: tương
    thích với 5 cặp cải thiện 25 điểm và 45 cặp không đổi, hay cải
    thiện đều — phân bố, median và độ lệch của chênh cặp không in.
    Kiểm định t cặp đạt ý nghĩa 5% chỉ khi SD chênh cặp dưới ~8,80
    điểm; abstract không in SD/CI nên ý nghĩa thống kê không kiểm
    chứng được từ abstract.
    """
    drop = GAP_BEFORE - GAP_AFTER
    return {
        "drop_pt": drop,                                   # 2,50
        "relative_drop": drop / GAP_BEFORE,                # ~39,8%
        "before_over_after": GAP_BEFORE / GAP_AFTER,       # ~1,66x
        "total_point_pairs": drop * PAIRED_STARTS,         # 125
        "max_sd_diff_for_t_significance":
            float(drop) * math.sqrt(PAIRED_STARTS) / 2.009,
    }


def concentrated_gain_example():
    """Cùng mean giảm 2,50 điểm/cặp, phân bố dồn cục cực đoan khả thi."""
    return {
        "pairs_improving_25pt": F(125, 25),                # 5 cặp
        "pairs_unchanged": PAIRED_STARTS - 5,              # 45
        "share_of_pairs_carrying_gain": F(5, PAIRED_STARTS),
    }


def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (100 * (c - h), 100 * (c + h))
