import Lean
namespace TreePaths
def marks : List Bool → Nat
  | [] => 0
  | b :: tail => (if b then 1 else 0) + marks tail

def noPair : List Bool → Prop
  | [] => True
  | b :: tail => (b = true → true ∉ tail) ∧ noPair tail

theorem noTrue_marks_zero (bs : List Bool) (h : true ∉ bs) : marks bs = 0 := by
  induction bs with
  | nil => rfl
  | cons b bs ih =>
    have htail : true ∉ bs := fun ht => h (List.mem_cons_of_mem _ ht)
    have hzero := ih htail
    cases b with
    | false => simp [marks, hzero]
    | true => exact False.elim (h (by simp))

theorem noPair_atMostOne (bs : List Bool) (h : noPair bs) : marks bs ≤ 1 := by
  induction bs with
  | nil => decide
  | cons b bs ih =>
    have htail := ih h.2
    cases b with
    | false => simpa [marks] using htail
    | true => simp [marks, noTrue_marks_zero bs (h.1 rfl)]

def totalMarks : List (List Bool) → Nat
  | [] => 0
  | row :: rows => marks row + totalMarks rows

theorem disjoint_budget (rows : List (List Bool))
    (h : ∀ row ∈ rows, noPair row) : totalMarks rows ≤ rows.length := by
  induction rows with
  | nil => decide
  | cons a rows ih =>
    have hhead := noPair_atMostOne a (h a (by simp))
    have htail := ih (fun r hr => h r (List.mem_cons_of_mem _ hr))
    simp only [totalMarks, List.length_cons]
    omega

theorem tripod_half_impossible (rows : List (List Bool))
    (nonempty : 0 < rows.length) (h : ∀ row ∈ rows, noPair row)
    (marginalTotal : 2*totalMarks rows = 3*rows.length) : False := by
  have bound := disjoint_budget rows h
  omega

#print axioms disjoint_budget
#print axioms tripod_half_impossible
end TreePaths

namespace FourBranches

abbrev State := Fin 16
def bit (s : State) (i : Nat) : Nat := (s.val / 2^i) % 2
def pair (s : State) (i j : Nat) : Nat := bit s i * bit s j
def total (f : State → Nat) : List State → Nat
  | [] => 0
  | s :: tail => f s + total f tail

theorem one_row : ∀ s : State, bit s 0 + bit s 1 + bit s 2 + bit s 3 ≤
    1 + pair s 0 1 + pair s 0 2 + pair s 0 3 +
    pair s 1 2 + pair s 1 3 + pair s 2 3 := by decide

theorem count_pairs (ss : List State) :
    total (bit · 0) ss + total (bit · 1) ss + total (bit · 2) ss + total (bit · 3) ss ≤
    ss.length + total (pair · 0 1) ss + total (pair · 0 2) ss + total (pair · 0 3) ss +
    total (pair · 1 2) ss + total (pair · 1 3) ss + total (pair · 2 3) ss := by
  induction ss with
  | nil => decide
  | cons s tail ih =>
    have h := one_row s
    simp only [total, List.length_cons]
    omega

theorem sharp_lower (ss : List State) (h : Nat)
    (marg : ∀ i : Fin 4, 3 * total (bit · i.val) ss = ss.length)
    (upper : ∀ i j : Fin 4, i < j → total (pair · i.val j.val) ss ≤ h) :
    ss.length ≤ 18*h := by
  have a := count_pairs ss
  have h0 : 3 * total (bit · 0) ss = ss.length := marg 0
  have h1 : 3 * total (bit · 1) ss = ss.length := marg 1
  have h2 : 3 * total (bit · 2) ss = ss.length := marg 2
  have h3 : 3 * total (bit · 3) ss = ss.length := marg 3
  have h01 : total (pair · 0 1) ss ≤ h := upper 0 1 (by decide)
  have h02 : total (pair · 0 2) ss ≤ h := upper 0 2 (by decide)
  have h03 : total (pair · 0 3) ss ≤ h := upper 0 3 (by decide)
  have h12 : total (pair · 1 2) ss ≤ h := upper 1 2 (by decide)
  have h13 : total (pair · 1 3) ss ≤ h := upper 1 3 (by decide)
  have h23 : total (pair · 2 3) ss ≤ h := upper 2 3 (by decide)
  omega

def witness : List State := [1,1,1,2,2,2,4,4,4,8,8,8,3,5,9,6,10,12]
theorem sharp_witness :
    witness.length = 18 ∧ (∀ i : Fin 4, total (bit · i.val) witness = 6) ∧
    (∀ i j : Fin 4, i < j → total (pair · i.val j.val) witness = 1) := by decide

#print axioms sharp_lower
#print axioms sharp_witness
end FourBranches

