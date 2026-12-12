# These permutations are extracted from the supplied exact certificate models.
# Indices in JSON are zero-based; GAP images below are one-based.
# See local_models_provenance.json for source hashes and generator indices.
models := [
  [
    168,
    [
      [1, 2, 4, 3, 6, 5, 7],
      [1, 2, 5, 6, 3, 4, 7],
      [1, 3, 2, 4, 7, 6, 5],
      [2, 1, 3, 5, 4, 6, 7]
    ]
  ],
  [
    360,
    [
      [1, 2, 3, 5, 6, 4],
      [1, 2, 4, 3, 6, 5],
      [1, 3, 2, 4, 6, 5],
      [2, 1, 3, 4, 6, 5]
    ]
  ],
  [
    660,
    [
      [1, 2, 4, 3, 8, 11, 10, 5, 9, 7, 6],
      [1, 2, 5, 6, 3, 4, 7, 11, 10, 9, 8],
      [1, 3, 2, 4, 10, 8, 11, 6, 9, 5, 7],
      [2, 1, 3, 5, 4, 8, 9, 6, 7, 10, 11]
    ]
  ],
  [
    1092,
    [
      [1, 2, 4, 3, 8, 9, 10, 5, 6, 7, 13, 14, 11, 12],
      [1, 2, 6, 9, 12, 10, 3, 14, 7, 4, 8, 11, 5, 13],
      [1, 3, 2, 5, 4, 7, 6, 10, 14, 8, 12, 11, 13, 9],
      [2, 1, 3, 4, 13, 7, 6, 11, 10, 9, 8, 14, 5, 12]
    ]
  ],
  [
    2448,
    [
      [1, 2, 4, 3, 7, 8, 5, 6, 13, 12, 14, 10, 9, 11, 16, 15, 18, 17],
      [1, 2, 5, 7, 10, 3, 12, 4, 16, 8, 9, 6, 15, 13, 17, 18, 11, 14],
      [1, 3, 2, 5, 4, 6, 9, 11, 7, 13, 8, 17, 10, 15, 14, 18, 12, 16],
      [2, 1, 3, 4, 6, 5, 8, 7, 16, 12, 18, 10, 15, 17, 13, 9, 14, 11]
    ]
  ]
];;
if not IsBound(NumberPerfectGroups) then LoadPackage("perfgrp"); fi;
targets := [PSL(2,7),AlternatingGroup(6),PSL(2,11),PSL(2,13),PSL(2,17)];;
for model_index in [1..5] do
    data := models[model_index];;
    n := data[1];; G := Group(List(data[2],PermList));;
    Assert(0,Size(G)=n);
    Assert(0,IsSimpleGroup(G));
    Assert(0,IsomorphismGroups(G,PerfectGroup(IsPermGroup,n,1))<>fail);
    Assert(0,IsomorphismGroups(G,targets[model_index])<>fail);
    Print("Model ",n,": size, simplicity, catalogue and named-group identifications verified\n");
od;
Print("ALL FIVE CERTIFICATE MODELS VERIFIED\n");
QUIT;
