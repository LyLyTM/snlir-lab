"""6 bảng kiểm toán số liệu abstract arXiv:2612.48983 (SNLIR)."""

import snlir_lab as S


def pct(fr):
    return f"{float(fr * 100):.2f}%"


print("== Bảng 1: Đổi 2/32 module, tiết kiệm 93% emission ==")
e = S.emission_arithmetic()
print(f"Module đổi {pct(e['changed_share'])}; phát sinh lại "
      f"{pct(e['emitted_share'])}; nếu tỉ lệ đều tiết kiệm "
      f"{pct(e['uniform_saving'])}")
print(f"Phần phát sinh dư {float(e['excess_emitted_pt']):.2f} điểm "
      f"({float(e['emitted_over_changed']):.2f}x phần module đổi, tương "
      f"đương {float(e['equivalent_uniform_modules']):.2f} module đều)")
print("Số lần sửa kiểm soát / kích thước mã tuyệt đối / độ lệch: không in.")

print("\n== Bảng 2: Thua 4,03 điểm sau 10 đề xuất (graph attention) ==")
t = S.trail_decomposition()
print(f"2,49 (lịch đã thăm, {pct(t['visited_share'])}) + 1,54 (chọn, "
      f"{pct(t['selection_share'])}) = {float(t['sum']):.2f} điểm; "
      f"trung bình {float(t['per_proposal_avg']):.3f} điểm/đề xuất")
for base, rel in S.trail_relative_readings().items():
    print(f"  nếu điểm nền {base}: thua tương đối {pct(rel)} "
          f"(điểm tuyệt đối không in)")

print("\n== Bảng 3: 41.088 revision / 896 schedule ==")
r = S.revision_census()
print(f"Trung bình {float(r['revisions_per_schedule']):.3f} "
      f"revision/schedule; thước đo sức dự đoán in trong abstract: "
      f"{r['predictive_metrics_printed']}")

print("\n== Bảng 4: Controller 64/64 — cả bản đồ hoán vị ==")
c = S.controller_ceiling()
lo, hi = S.wilson(64, 64)
print(f"Bản đồ thật 64/64, hoán vị 64/64, chênh quan sát "
      f"{float(c['observed_difference']):.0f} điểm; Wilson 95% "
      f"[{lo:.1f}; {hi:.1f}]%, rule-of-three hỏng thật "
      f"≲ {pct(c['rule_of_three_failure_upper'])}")
print("Số đề xuất/chi phí tới đích mỗi điều kiện: không in (chạm trần).")

print("\n== Bảng 5: Expected improvement, mean gap 6,28% -> 3,78% ==")
g = S.ei_gap_arithmetic()
print(f"Giảm {float(g['drop_pt']):.2f} điểm ({pct(g['relative_drop'])} "
      f"tương đối, {float(g['before_over_after']):.2f}x) trên 50 cặp; "
      f"tổng {float(g['total_point_pairs']):.0f} điểm-cặp")
print(f"t cặp có ý nghĩa 5% chỉ khi SD chênh cặp < "
      f"{g['max_sd_diff_for_t_significance']:.2f} điểm (SD/CI không in)")

print("\n== Bảng 6: Cùng mean, phân bố dồn cục khả thi ==")
x = S.concentrated_gain_example()
print(f"{int(x['pairs_improving_25pt'])} cặp cải thiện 25 điểm + "
      f"{x['pairs_unchanged']} cặp không đổi cho cùng mean giảm 2,50 "
      f"điểm; chỉ {pct(x['share_of_pairs_carrying_gain'])} số cặp mang "
      f"toàn bộ gain — median/phân bố không in.")
