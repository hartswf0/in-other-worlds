# S193 — N64Recomp

## Public

**Coordinates:** N64Recomp project.  
**Evidence status:** Source-checked preliminary dossier. Evidence pass: 2.

**REGISTER ONLY — inherited site statement:** Existing game code can be statically translated for contemporary execution.

**Source leads (not all inspected):** [https://github.com/N64Recomp/N64Recomp](https://github.com/N64Recomp/N64Recomp)

**CHECKED — source account (pass 2):** N64: Recompiled describes a static translator from N64 binary code to C. [https://github.com/N64Recomp/N64Recomp/blob/main/README.md](https://github.com/N64Recomp/N64Recomp/blob/main/README.md)

## Operational

**NOT RETRIEVED — operational record targets:** Recompiler source, input metadata, generated code and test logs

**CHECKED — source account (pass 2):** Symbols and metadata partition the binary into functions; instructions are translated literally, e.g. addiu to an ADD32 macro in generated C. [https://github.com/N64Recomp/N64Recomp/blob/main/README.md](https://github.com/N64Recomp/N64Recomp/blob/main/README.md)

**Execution / inspection:** No historical apparatus was operated, and no model benchmark was independently run for this dossier. Source inspection does not establish successful execution.

## Subterranean

**OPEN — unresolved record / counter-record targets:** Locate unsupported instructions, library dependencies and differences in runtime behavior.

**CHECKED / OPEN — documented limitation or unresolved comparison (pass 2):** Symbol metadata and runtime support are required. Recompiled functions alone are not complete games; speed and equivalence claims require tests. [https://github.com/N64Recomp/N64Recomp/blob/main/README.md](https://github.com/N64Recomp/N64Recomp/blob/main/README.md)

## Environmental

**NOT RETRIEVED — material and institutional record targets:** Original binary rights, build toolchain, emulator/runtime support.

**CHECKED — source account (pass 2):** Host C compiler and associated runtime; binary and metadata must be obtained separately. [https://github.com/N64Recomp/N64Recomp/blob/main/README.md](https://github.com/N64Recomp/N64Recomp/blob/main/README.md)

## Historical

**NOT RETRIEVED — chronological record targets:** Repository versions and example ports.

**CHECKED — source account (pass 2):** README credits jamulator and IDO static recompilation precedents; blob 82b84af798abb3c2a19ccc3729b3f830f4d6551d. [https://github.com/N64Recomp/N64Recomp/blob/main/README.md](https://github.com/N64Recomp/N64Recomp/blob/main/README.md)
