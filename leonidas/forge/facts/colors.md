# Colors (Observer, FORGE pass 1)

Source: `/home/user/ldraw/ldraw-parts-library/complete/ldraw/LDConfig.ldr` (header
`!LDRAW_ORG Configuration UPDATE 2022-03-31`; 204 `!COLOUR` lines). The mirror also ships
`colors/ldconfig.ldr` dated 2023-04-13, which is not used here. The LEGO names come from the comment line above each entry.

| LDraw code | LDraw name | VALUE | EDGE | Comment in file (LEGO ID - name) | LDConfig line |
|---|---|---|---|---|---|
| 0 | Black | #1B2A34 | #808080 | LEGOID 26 - Black | 31 |
| 1 | Blue | #1E5AA8 | #333333 | LEGOID 23 - Bright Blue | 33 |
| 4 | Red | #B40000 | #333333 | LEGOID 21 - Bright Red | 39 |
| 14 | Yellow | #FAC80A | #333333 | LEGOID 24 - Bright Yellow | 59 |
| 15 | White | #F4F4F4 | #333333 | LEGOID 1 - White | 61 |
| 19 | Tan | #B0A06F | #333333 | LEGOID 5 - Brick Yellow | 67 |
| 71 | Light_Bluish_Grey | #969696 | #333333 | LEGOID 194 - Medium Stone Grey | 95 |
| 72 | Dark_Bluish_Grey | #646464 | #333333 | LEGOID 199 - Dark Stone Grey | 97 |
| 47 | Trans_Clear | #FCFCFC | #C9C9C9 (ALPHA 128) | LEGOID 40 - Transparent | 236 |

## Which colors a part was made in: not known here

The LDraw library **does not record which colors a part was produced in.** A `.dat` file holds
geometry and uses color 16 ("main color", inherited) and 24 (edge). Any code from `LDConfig.ldr` can
be applied to any part. So every part–color pair in the design, for example "3811 in Light_Bluish_Grey"
or "2408 in Trans_Clear", is on rung **R0 (assumed)**.

Second source tried: Rebrickable's public CSV downloads on `cdn.rebrickable.com`
(`/media/downloads/colors.csv.gz`). **Blocked:** the agent proxy refused the CONNECT with
HTTP 403 (`connect_rejected`: "this session's network settings don't allow this host"). The other
Rebrickable files (`elements`, `parts`, `inventory_parts`) are on the same host, so they are blocked too.
Per instructions I stopped there and did not probe other hosts. **No `part_colors.csv` was built.**

To lift part–color pairs above R0, someone must allow `cdn.rebrickable.com` for this
environment, or supply the CSVs. Then join `elements.csv` (part_num, color_id) with
`colors.csv`, and map Rebrickable color IDs to LDraw codes. Rebrickable's `colors.csv` carries
LDraw IDs in its external-ID data; that is R0 from memory and has not been checked here.
