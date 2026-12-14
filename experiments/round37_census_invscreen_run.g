# Round 37, track census: run the involution screen (round37_census_invscreen.g) on simple groups S whose order is
# divisible by 7*11 (C1) resp. 7*13 (C2) and which are not PSL(2,q) (excluded for every field, R35 section 3.2).
# Usage: nice -n 10 bash -c 'ulimit -v 3000000; gap -q -o 2500m experiments/round37_census_invscreen_run.g < /dev/null'
Read("experiments/round37_census_invscreen.g");
C1 := function(S, nm, pp) return Screen(S, "C1", nm, 3, 11, 4, pp); end;;
C2 := function(S, nm, pp) return Screen(S, "C2", nm, 2, 13, 6, pp); end;;
# positive control: census class (4,3,8,5) has a PSL(2,13) image (R35 certificate)
Screen(PSL(2,13), "(4,3,8,5)", "PSL(2,13) [control]", 3, 13, 5, fail);
# --- C1 ---
C1(PSL(3,11), "PSL(3,11)", fail);
S := Prim(266, 175560);; C1(S, "J1", ClassData(S, "J1"));
S := Prim(100, 44352000);; C1(S, "HS", ClassData(S, "HS"));
S := Prim(275, 898128000);; C1(S, "McL", ClassData(S, "McL"));
S := PSU(6,2);; C1(S, "PSU(6,2)", ClassData(S, "U6(2)"));
S := Prim(276, 495766656000);; C1(S, "Co3", ClassData(S, "Co3"));
# --- C2 ---
C2(PSL(3,9), "PSL(3,9)", fail);
C2(PSL(3,13), "PSL(3,13)", fail);
C2(PSU(3,13), "PSU(3,13)", fail);
C2(PSL(3,16), "PSL(3,16)", fail);
C2(SuzukiGroup(IsPermGroup, 8), "Sz(8)", fail);
S := Prim(351, 4245696);; C2(S, "G2(3)", ClassData(S, "G2(3)"));
S := Prim(819, 211341312);; C2(S, "3D4(2)", ClassData(S, "3D4(2)"));
S := Prim(416, 251596800);; C2(S, "G2(4)", ClassData(S, "G2(4)"));
S := PSp(6,3);; C2(S, "PSp(6,3)", ClassData(S, "S6(3)"));
S := PSU(4,5);; C2(S, "PSU(4,5)", ClassData(S, "U4(5)"));
S := PSp(4,13);; C2(S, "PSp(4,13)", fail);
S := Image(IsomorphismPermGroup(ReeGroup(27)));; C2(S, "Ree(27)", ClassData(S, "R(27)"));
QUIT;
