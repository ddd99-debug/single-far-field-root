import SFF.Irregular
/-! Rational enclosures from the actual trigonometric initial values.
    Check with python3 start32.py. No computed interval is a premise. -/
noncomputable section
open Real
namespace SingleWave.Seed

structure Initial (x : ℝ) : Prop where
  pos : 0 < ir x 31
  low : 1 ≤ ir x 32
  high : ir x 32 ≤ 2
  lower : 0.97 * ir x 31 ≤ ir x 32
  upper : ir x 32 ≤ ir x 31

set_option maxHeartbeats 6000000 in
theorem table_a : Initial a ∧ ∀ n : ℕ, 1 ≤ n → n ≤ 32 → 1 ≤ ir a n ∧ ir a n ≤ 1.3 := by
  have w : 704804705259230243 / 1000000000000000000 ≤ a ∧ a ≤ 140960941051846049 / 200000000000000000 := by
    constructor <;> linarith [fineA.1,fineA.2]
  have z : 0.4967496725555504 ≤ a^2 ∧ a^2 ≤ 0.4967496725555505 := by
    constructor <;> nlinarith [w.1,w.2]
  have e : cos a = cos a ∧ sin a = sin a := by exact ⟨rfl,rfl⟩
  have h0 : 0.76173809483606053 ≤ ir a 0 ∧ ir a 0 ≤ 0.76173809483606055 := by
    rw [ir_zero,e.1]
    exact cos_box
  have h1 : 1.2183705465934334 ≤ ir a 1 ∧ ir a 1 ≤ 1.2183705465934335 := by
    rw [ir_one a_pos,e.1,e.2]
    have p := mul_le_mul w.1 sin_box.1 (by norm_num) a_pos.le
    have q := mul_le_mul w.2 sin_box.2 (by linarith [sin_box.1]) (by norm_num)
    constructor <;> linarith [cos_box.1,cos_box.2]
  have h2 := enclose a_pos z 0 h0 h1 1.0922394968657994 1.0922394968657996
    (by norm_num [den]) (by norm_num [den])
  have h3 := enclose a_pos z 1 h1 h2 1.0518911521943583 1.0518911521943586
    (by norm_num [den]) (by norm_num [den])
  have h4 := enclose a_pos z 2 h2 h3 1.0363891632680632 1.0363891632680637
    (by norm_num [den]) (by norm_num [den])
  have h5 := enclose a_pos z 3 h3 h4 1.0280950904836722 1.0280950904836728
    (by norm_num [den]) (by norm_num [den])
  have h6 := enclose a_pos z 4 h4 h5 1.0228948280847476 1.0228948280847483
    (by norm_num [den]) (by norm_num [den])
  have h7 := enclose a_pos z 5 h5 h6 1.0193234581577984 1.0193234581577992
    (by norm_num [den]) (by norm_num [den])
  have h8 := enclose a_pos z 6 h6 h7 1.0167177008710811 1.016717700871082
    (by norm_num [den]) (by norm_num [den])
  have h9 := enclose a_pos z 7 h7 h8 1.0147320201100298 1.0147320201100308
    (by norm_num [den]) (by norm_num [den])
  have h10 := enclose a_pos z 8 h8 h9 1.0131683848623853 1.0131683848623864
    (by norm_num [den]) (by norm_num [den])
  have h11 := enclose a_pos z 9 h9 h10 1.0119050570460412 1.0119050570460424
    (by norm_num [den]) (by norm_num [den])
  have h12 := enclose a_pos z 10 h10 h11 1.0108630465627616 1.0108630465627629
    (by norm_num [den]) (by norm_num [den])
  have h13 := enclose a_pos z 11 h11 h12 1.009988849161466 1.0099888491614674
    (by norm_num [den]) (by norm_num [den])
  have h14 := enclose a_pos z 12 h12 h13 1.0092449293283125 1.009244929328314
    (by norm_num [den]) (by norm_num [den])
  have h15 := enclose a_pos z 13 h13 h14 1.0086041737343077 1.0086041737343093
    (by norm_num [den]) (by norm_num [den])
  have h16 := enclose a_pos z 14 h14 h15 1.0080465073403453 1.008046507340347
    (by norm_num [den]) (by norm_num [den])
  have h17 := enclose a_pos z 15 h15 h16 1.0075567480118597 1.0075567480118615
    (by norm_num [den]) (by norm_num [den])
  have h18 := enclose a_pos z 16 h16 h17 1.0071232010227323 1.0071232010227342
    (by norm_num [den]) (by norm_num [den])
  have h19 := enclose a_pos z 17 h17 h18 1.0067367118453917 1.0067367118453937
    (by norm_num [den]) (by norm_num [den])
  have h20 := enclose a_pos z 18 h18 h19 1.0063900118313022 1.0063900118313043
    (by norm_num [den]) (by norm_num [den])
  have h21 := enclose a_pos z 19 h19 h20 1.0060772562766062 1.0060772562766084
    (by norm_num [den]) (by norm_num [den])
  have h22 := enclose a_pos z 20 h20 h21 1.0057936919494137 1.005793691949416
    (by norm_num [den]) (by norm_num [den])
  have h23 := enclose a_pos z 21 h21 h22 1.0055354136302297 1.0055354136302321
    (by norm_num [den]) (by norm_num [den])
  have h24 := enclose a_pos z 22 h22 h23 1.0052991830452962 1.0052991830452987
    (by norm_num [den]) (by norm_num [den])
  have h25 := enclose a_pos z 23 h23 h24 1.0050822922995455 1.0050822922995481
    (by norm_num [den]) (by norm_num [den])
  have h26 := enclose a_pos z 24 h24 h25 1.0048824595504466 1.0048824595504493
    (by norm_num [den]) (by norm_num [den])
  have h27 := enclose a_pos z 25 h25 h26 1.0046977483778268 1.0046977483778296
    (by norm_num [den]) (by norm_num [den])
  have h28 := enclose a_pos z 26 h26 h27 1.0045265047988427 1.0045265047988456
    (by norm_num [den]) (by norm_num [den])
  have h29 := enclose a_pos z 27 h27 h28 1.0043673075811316 1.0043673075811347
    (by norm_num [den]) (by norm_num [den])
  have h30 := enclose a_pos z 28 h28 h29 1.0042189286895668 1.00421892868957
    (by norm_num [den]) (by norm_num [den])
  have h31 := enclose a_pos z 29 h29 h30 1.0040803015344774 1.0040803015344807
    (by norm_num [den]) (by norm_num [den])
  have h32 := enclose a_pos z 30 h30 h31 1.0039504952831111 1.0039504952831145
    (by norm_num [den]) (by norm_num [den])
  constructor
  · refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith only [h31.1,h31.2,h32.1,h32.2]
  intro n hn he
  interval_cases n
  · exact ⟨(le_trans (by norm_num) h1.1),(le_trans h1.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h2.1),(le_trans h2.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h3.1),(le_trans h3.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h4.1),(le_trans h4.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h5.1),(le_trans h5.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h6.1),(le_trans h6.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h7.1),(le_trans h7.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h8.1),(le_trans h8.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h9.1),(le_trans h9.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h10.1),(le_trans h10.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h11.1),(le_trans h11.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h12.1),(le_trans h12.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h13.1),(le_trans h13.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h14.1),(le_trans h14.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h15.1),(le_trans h15.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h16.1),(le_trans h16.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h17.1),(le_trans h17.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h18.1),(le_trans h18.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h19.1),(le_trans h19.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h20.1),(le_trans h20.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h21.1),(le_trans h21.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h22.1),(le_trans h22.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h23.1),(le_trans h23.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h24.1),(le_trans h24.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h25.1),(le_trans h25.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h26.1),(le_trans h26.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h27.1),(le_trans h27.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h28.1),(le_trans h28.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h29.1),(le_trans h29.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h30.1),(le_trans h30.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h31.1),(le_trans h31.2 (by norm_num))⟩
  · exact ⟨(le_trans (by norm_num) h32.1),(le_trans h32.2 (by norm_num))⟩

theorem start_a : Initial a := table_a.1

set_option maxHeartbeats 6000000 in
theorem table_b : Initial b ∧ ∀ n : ℕ, 1 ≤ n → n ≤ 32 → (if n ≤ 2 then 5 else 1) ≤ |ir b n| ∧ |ir b n| ≤ 25 := by
  have w : 698799001243881671 / 100000000000000000 ≤ b ∧ b ≤ 698799001243881673 / 100000000000000000 := by
    constructor <;> linarith [fineB.1,fineB.2]
  have z : 48.8320044139446537 ≤ b^2 ∧ b^2 ≤ 48.832004413944654 := by
    constructor <;> nlinarith [w.1,w.2]
  have e : cos b = cos a ∧ sin b = sin a := by simp [b]
  have h0 : 0.76173809483606053 ≤ ir b 0 ∧ ir b 0 ≤ 0.76173809483606055 := by
    rw [ir_zero,e.1]
    exact cos_box
  have h1 : 5.2891525522385957 ≤ ir b 1 ∧ ir b 1 ≤ 5.2891525522385959 := by
    rw [ir_one b_pos,e.1,e.2]
    have p := mul_le_mul w.1 sin_box.1 (by norm_num) b_pos.le
    have q := mul_le_mul w.2 sin_box.2 (by linarith [sin_box.1]) (by norm_num)
    constructor <;> linarith [cos_box.1,cos_box.2]
  have h2 := enclose b_pos z 0 h0 h1 (-7.1099134508628378) (-7.1099134508628371)
    (by norm_num [den]) (by norm_num [den])
  have h3 := enclose b_pos z 1 h1 h2 (-24.3285748359922877) (-24.3285748359922861)
    (by norm_num [den]) (by norm_num [den])
  have h4 := enclose b_pos z 2 h2 h3 (-14.4088226926980442) (-14.4088226926980414)
    (by norm_num [den]) (by norm_num [den])
  have h5 := enclose b_pos z 3 h3 h4 4.4485276847012914 4.4485276847012956
    (by norm_num [den]) (by norm_num [den])
  have h6 := enclose b_pos z 4 h4 h5 11.5557165062121666 11.5557165062121723
    (by norm_num [den]) (by norm_num [den])
  have h7 := enclose b_pos z 5 h5 h6 10.03662193603812 10.0366219360381272
    (by norm_num [den]) (by norm_num [den])
  have h8 := enclose b_pos z 6 h6 h7 7.1428332209732692 7.142833220973278
    (by norm_num [den]) (by norm_num [den])
  have h9 := enclose b_pos z 7 h7 h8 5.2208396261430434 5.2208396261430537
    (by norm_num [den]) (by norm_num [den])
  have h10 := enclose b_pos z 8 h8 h9 4.1409669841163015 4.1409669841163132
    (by norm_num [den]) (by norm_num [den])
  have h11 := enclose b_pos z 9 h9 h10 3.502009431062881 3.5020094310628941
    (by norm_num [den]) (by norm_num [den])
  have h12 := enclose b_pos z 10 h10 h11 3.0833516297246472 3.0833516297246616
    (by norm_num [den]) (by norm_num [den])
  have h13 := enclose b_pos z 11 h11 h12 2.7859426906023184 2.785942690602334
    (by norm_num [den]) (by norm_num [den])
  have h14 := enclose b_pos z 12 h12 h13 2.5628815937246026 2.5628815937246194
    (by norm_num [den]) (by norm_num [den])
  have h15 := enclose b_pos z 13 h13 h14 2.3891355327226996 2.3891355327227175
    (by norm_num [den]) (by norm_num [den])
  have h16 := enclose b_pos z 14 h14 h15 2.2499245813354046 2.2499245813354236
    (by norm_num [den]) (by norm_num [den])
  have h17 := enclose b_pos z 15 h15 h16 2.1358812999283393 2.1358812999283593
    (by norm_num [den]) (by norm_num [den])
  have h18 := enclose b_pos z 16 h16 h17 2.040757207212483 2.0407572072125039
    (by norm_num [den]) (by norm_num [den])
  have h19 := enclose b_pos z 17 h17 h18 1.9602171569686501 1.9602171569686719
    (by norm_num [den]) (by norm_num [den])
  have h20 := enclose b_pos z 18 h18 h19 1.8911566822975549 1.8911566822975775
    (by norm_num [den]) (by norm_num [den])
  have h21 := enclose b_pos z 19 h19 h20 1.8312934347294596 1.831293434729483
    (by norm_num [den]) (by norm_num [den])
  have h22 := enclose b_pos z 20 h20 h21 1.7789117152414186 1.7789117152414427
    (by norm_num [den]) (by norm_num [den])
  have h23 := enclose b_pos z 21 h21 h22 1.7326968681675488 1.7326968681675736
    (by norm_num [den]) (by norm_num [den])
  have h24 := enclose b_pos z 22 h22 h23 1.6916246106116679 1.6916246106116934
    (by norm_num [den]) (by norm_num [den])
  have h25 := enclose b_pos z 23 h23 h24 1.6548851138186209 1.6548851138186471
    (by norm_num [den]) (by norm_num [den])
  have h26 := enclose b_pos z 24 h24 h25 1.621829723481635 1.6218297234816618
    (by norm_num [den]) (by norm_num [den])
  have h27 := enclose b_pos z 25 h25 h26 1.5919328099845711 1.5919328099845985
    (by norm_num [den]) (by norm_num [den])
  have h28 := enclose b_pos z 26 h26 h27 1.5647639605109096 1.5647639605109375
    (by norm_num [den]) (by norm_num [den])
  have h29 := enclose b_pos z 27 h27 h28 1.5399673831572026 1.539967383157231
    (by norm_num [den]) (by norm_num [den])
  have h30 := enclose b_pos z 28 h28 h29 1.5172464314395541 1.517246431439583
    (by norm_num [den]) (by norm_num [den])
  have h31 := enclose b_pos z 29 h29 h30 1.4963518234785469 1.4963518234785763
    (by norm_num [den]) (by norm_num [den])
  have h32 := enclose b_pos z 30 h30 h31 1.4770725665342066 1.4770725665342365
    (by norm_num [den]) (by norm_num [den])
  constructor
  · refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith only [h31.1,h31.2,h32.1,h32.2]
  intro n hn he
  interval_cases n
  · rw [abs_of_pos (by linarith only [h1.1,h1.2] : 0 < ir b 1)]
    norm_num
    constructor <;> linarith only [h1.1,h1.2]
  · rw [abs_of_neg (by linarith only [h2.1,h2.2] : ir b 2 < 0)]
    norm_num
    constructor <;> linarith only [h2.1,h2.2]
  · rw [abs_of_neg (by linarith only [h3.1,h3.2] : ir b 3 < 0)]
    norm_num
    constructor <;> linarith only [h3.1,h3.2]
  · rw [abs_of_neg (by linarith only [h4.1,h4.2] : ir b 4 < 0)]
    norm_num
    constructor <;> linarith only [h4.1,h4.2]
  · rw [abs_of_pos (by linarith only [h5.1,h5.2] : 0 < ir b 5)]
    norm_num
    constructor <;> linarith only [h5.1,h5.2]
  · rw [abs_of_pos (by linarith only [h6.1,h6.2] : 0 < ir b 6)]
    norm_num
    constructor <;> linarith only [h6.1,h6.2]
  · rw [abs_of_pos (by linarith only [h7.1,h7.2] : 0 < ir b 7)]
    norm_num
    constructor <;> linarith only [h7.1,h7.2]
  · rw [abs_of_pos (by linarith only [h8.1,h8.2] : 0 < ir b 8)]
    norm_num
    constructor <;> linarith only [h8.1,h8.2]
  · rw [abs_of_pos (by linarith only [h9.1,h9.2] : 0 < ir b 9)]
    norm_num
    constructor <;> linarith only [h9.1,h9.2]
  · rw [abs_of_pos (by linarith only [h10.1,h10.2] : 0 < ir b 10)]
    norm_num
    constructor <;> linarith only [h10.1,h10.2]
  · rw [abs_of_pos (by linarith only [h11.1,h11.2] : 0 < ir b 11)]
    norm_num
    constructor <;> linarith only [h11.1,h11.2]
  · rw [abs_of_pos (by linarith only [h12.1,h12.2] : 0 < ir b 12)]
    norm_num
    constructor <;> linarith only [h12.1,h12.2]
  · rw [abs_of_pos (by linarith only [h13.1,h13.2] : 0 < ir b 13)]
    norm_num
    constructor <;> linarith only [h13.1,h13.2]
  · rw [abs_of_pos (by linarith only [h14.1,h14.2] : 0 < ir b 14)]
    norm_num
    constructor <;> linarith only [h14.1,h14.2]
  · rw [abs_of_pos (by linarith only [h15.1,h15.2] : 0 < ir b 15)]
    norm_num
    constructor <;> linarith only [h15.1,h15.2]
  · rw [abs_of_pos (by linarith only [h16.1,h16.2] : 0 < ir b 16)]
    norm_num
    constructor <;> linarith only [h16.1,h16.2]
  · rw [abs_of_pos (by linarith only [h17.1,h17.2] : 0 < ir b 17)]
    norm_num
    constructor <;> linarith only [h17.1,h17.2]
  · rw [abs_of_pos (by linarith only [h18.1,h18.2] : 0 < ir b 18)]
    norm_num
    constructor <;> linarith only [h18.1,h18.2]
  · rw [abs_of_pos (by linarith only [h19.1,h19.2] : 0 < ir b 19)]
    norm_num
    constructor <;> linarith only [h19.1,h19.2]
  · rw [abs_of_pos (by linarith only [h20.1,h20.2] : 0 < ir b 20)]
    norm_num
    constructor <;> linarith only [h20.1,h20.2]
  · rw [abs_of_pos (by linarith only [h21.1,h21.2] : 0 < ir b 21)]
    norm_num
    constructor <;> linarith only [h21.1,h21.2]
  · rw [abs_of_pos (by linarith only [h22.1,h22.2] : 0 < ir b 22)]
    norm_num
    constructor <;> linarith only [h22.1,h22.2]
  · rw [abs_of_pos (by linarith only [h23.1,h23.2] : 0 < ir b 23)]
    norm_num
    constructor <;> linarith only [h23.1,h23.2]
  · rw [abs_of_pos (by linarith only [h24.1,h24.2] : 0 < ir b 24)]
    norm_num
    constructor <;> linarith only [h24.1,h24.2]
  · rw [abs_of_pos (by linarith only [h25.1,h25.2] : 0 < ir b 25)]
    norm_num
    constructor <;> linarith only [h25.1,h25.2]
  · rw [abs_of_pos (by linarith only [h26.1,h26.2] : 0 < ir b 26)]
    norm_num
    constructor <;> linarith only [h26.1,h26.2]
  · rw [abs_of_pos (by linarith only [h27.1,h27.2] : 0 < ir b 27)]
    norm_num
    constructor <;> linarith only [h27.1,h27.2]
  · rw [abs_of_pos (by linarith only [h28.1,h28.2] : 0 < ir b 28)]
    norm_num
    constructor <;> linarith only [h28.1,h28.2]
  · rw [abs_of_pos (by linarith only [h29.1,h29.2] : 0 < ir b 29)]
    norm_num
    constructor <;> linarith only [h29.1,h29.2]
  · rw [abs_of_pos (by linarith only [h30.1,h30.2] : 0 < ir b 30)]
    norm_num
    constructor <;> linarith only [h30.1,h30.2]
  · rw [abs_of_pos (by linarith only [h31.1,h31.2] : 0 < ir b 31)]
    norm_num
    constructor <;> linarith only [h31.1,h31.2]
  · rw [abs_of_pos (by linarith only [h32.1,h32.2] : 0 < ir b 32)]
    norm_num
    constructor <;> linarith only [h32.1,h32.2]

theorem start_b : Initial b := table_b.1

end SingleWave.Seed
