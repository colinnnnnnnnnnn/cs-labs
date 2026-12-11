(* ========================================================= *)
(* LAB 6: HASH FUNCTIONS & DIGITAL SIGNATURES (k = 20, i = 21) *)
(* ========================================================= *)

(* ========================================================= *)
(* SARCINA 2: RSA DIGITAL SIGNATURE (>= 3072-bit) | NTLM     *)
(* ========================================================= *)
Print["=== SARCINA 2: RSA (Hash: NTLM) ==="];

utf16leBytes = ByteArray[Riffle[ToCharacterCode[m], 0]];
h1 = Hash[utf16leBytes, "MD4"];
h1Hex = IntegerString[h1, 16, 32];

Print["NTLM Hash (Hex): ", h1Hex];
Print["NTLM Hash (Dec) h1: ", h1];

pRsa = RandomPrime[{2^1535, 2^1536 - 1}];
qRsa = RandomPrime[{2^1535, 2^1536 - 1}];
n = pRsa * qRsa;
While[BitLength[n] < 3072,
  pRsa = RandomPrime[{2^1535, 2^1536 - 1}];
  qRsa = RandomPrime[{2^1535, 2^1536 - 1}];
  n = pRsa * qRsa;
];

phi = (pRsa - 1) * (qRsa - 1);
e = 65537;
d = PowerMod[e, -1, phi];

Print["BitLength[n]: ", BitLength[n]];
Print["p (RSA): ", pRsa];
Print["q (RSA): ", qRsa];
Print["n: ", n];
Print["phi(n): ", phi];
Print["e: ", e];
Print["d: ", d];

sRsa = PowerMod[h1, d, n];
h1Verify = PowerMod[sRsa, e, n];

Print["Signature s: ", sRsa];
Print["Verified h1': ", h1Verify];
Print["RSA Signature Valid?: ", h1 == h1Verify];

(* ========================================================= *)
(* SARCINA 3: ELGAMAL SIGNATURE (2048-bit) | Whirlpool       *)
(* ========================================================= *)
Print["=== SARCINA 3: ELGAMAL (Hash: Whirlpool) ==="];

h2Hex = "f941d03c43aa3a6915b9a0c1fe6910983d54311944cc9aaed47f83269700068fec6e37a6c54fe658a470e3b2f4b43fb49a347a875d2b77be8ec0e77edb0fb8cb";
h2 = FromDigits[h2Hex, 16];

Print["Whirlpool Hash (Hex): ", h2Hex];
Print["Whirlpool Hash (Dec) h2: ", h2];

pEl = 32317006071311007300153513477825163362488057133489075174588434139269806834136210002792056362640164685458556357935330816928829023080573472625273554742461245741026202527916572972862706300325263428213145766931414223654220941111348629991657478268034230553086349050635557712219187890332729569696129743856241741236237225197346402691855797767976823014625397933058015226858730761197532436467475855460715043896844940366130497697812854295958659597567051283852132784468522925504568272879113720098931873959143374175837826000278034973198552060607533234122603254684088120031105907484281003994966956119696956248629032338072839127039;
g = 2;

x = RandomInteger[{2, pEl - 2}];
y = PowerMod[g, x, pEl];

kEph = RandomInteger[{2, pEl - 2}];
While[GCD[kEph, pEl - 1] != 1, kEph = RandomInteger[{2, pEl - 2}]];

r = PowerMod[g, kEph, pEl];
kInv = PowerMod[kEph, -1, pEl - 1];
sEl = Mod[(h2 - x * r) * kInv, pEl - 1];

Print["Private key x: ", x];
Print["Public key y: ", y];
Print["Ephemeral k: ", kEph];
Print["Signature r: ", r];
Print["Signature s: ", sEl];

leftSide = PowerMod[g, h2, pEl];
rightSide = Mod[PowerMod[y, r, pEl] * PowerMod[r, sEl, pEl], pEl];

Print["Left side (g^h2 mod p): ", leftSide];
Print["Right side (y^r * r^s mod p): ", rightSide];
Print["ElGamal Signature Valid?: ", leftSide == rightSide];
