# Batch 02B Pre-Apply Review

- Branch: feat/v0.8-migrate-batch-02b
- Source commit: b77bc7282562a85cd3e16bf1adc1676f08129605
- Batch config: config/migrations/batch-02b.yaml
- Dry-run report: reports/migration/dry-run/batch-02b.md
- Dry-run status: PASS
- Dry-run blockers: 0

## Runtime Snapshot

- Runtime skill count: 53
- Unclassified runtime skill count: 37
- Canonical duplicate count: 0
- Skill registry checksum: 79fc8a27a5848fdc9f42ea1086b371a79057ef849ed91ce15d815a432c02746f
- Legal HIGH: 82
- Legal MEDIUM: 2193

## Source Skill Checksums

| Skill | Source path | SHA-256 directory checksum |
|---|---|---|
| dieu-hanh-ubnd-xa | skills/unclassified/dieu-hanh-ubnd-xa | 792475af2c7b53f4ee6164e3b5ee4610e640bcf1dc983a2948dd80601e959113 |
| quan-he-cap-tren-ubnd-xa | skills/unclassified/quan-he-cap-tren-ubnd-xa | 1ddef76918de1651fd55d118be032d123a3852e20af5909fdb78f2077594a661 |
| lua-chon-nha-thau-hop-dong-xa | skills/unclassified/lua-chon-nha-thau-hop-dong-xa | db131de44301339e340942b026ee54231a3cb863ad704fa1225b987e6af6dc24 |
| tu-van-phap-luat | skills/unclassified/tu-van-phap-luat | 2e006740a7c4069ac064d80940bf3960b95cc7cd606b8798195437138a27bf8a |
| phong-chong-te-nan-xa-hoi-xa | skills/unclassified/phong-chong-te-nan-xa-hoi-xa | 13d87764aef94a39b819ab200234a5d7c1068f8a10851d6dde065de8489e4734 |
| dan-toc-ton-giao-xa | skills/unclassified/dan-toc-ton-giao-xa | 03af4da2781e08773152b5174d0f5597928f411a6f40a41b905834a314c503cc |

## High-Risk Review

| Skill | Authority sensitivity | Legal risk | Local context | Probable/ambiguous citation | Unresolved local document | Provision pending | Migration guard required |
|---|---|---|---|---|---|---|---|
| dieu-hanh-ubnd-xa | High: UBND/Chairperson signing, delegation, meeting procedure | High: 29/29 references pending verification | Nghia Lam and local UBND working regulation context present | None marked probable/ambiguous before apply | 7 local QD/NQ/CV-like citations pending | Not reviewed | YES: do not hard-code Chairperson/UBND authority where legal basis remains unresolved |
| quan-he-cap-tren-ubnd-xa | High: reporting hierarchy, provincial guidance, delegation | High: 8/8 references pending verification | Nghia Lam, Nghe An, province/department context present | None marked probable/ambiguous before apply | 5 local QD/NQ/CV-like citations pending | Not reviewed | YES: do not infer delegation, hierarchy, or authorization without verified authority |
| lua-chon-nha-thau-hop-dong-xa | High: procurement approval, contractor selection, contract variation | High: 9/9 references pending verification | Commune procurement context present | None marked probable/ambiguous before apply | 0 local QD/NQ/CV-like citations detected | Not reviewed | YES: do not treat the commune as authorized for every package or approval path |
| tu-van-phap-luat | High: broad legal advisory across many fields | High: 152/152 references pending verification | Local advisory context present in source metadata/content | None marked probable/ambiguous before apply | 3 local QD/NQ/CV-like citations pending | Not reviewed | YES: do not convert candidate citations to confirmed; keep raw citations guarded |
| phong-chong-te-nan-xa-hoi-xa | High: police/specialized agency escalation, victim privacy | High: 8/8 references pending verification | Commune coordination context present | None marked probable/ambiguous before apply | 0 local QD/NQ/CV-like citations detected | Not reviewed | YES: preserve escalation guard for Công an and specialized agency matters |
| dan-toc-ton-giao-xa | High: religion, ethnicity, fundamental rights, upper agency authority | High: 6/6 references pending verification | Nghia Lam/local support context present | None marked probable/ambiguous before apply | 1 local QD/NQ/CV-like citation pending | Not reviewed | YES: preserve authority, fundamental-rights, and upper-specialized-agency guard |

## Apply Gate

Apply is allowed only for the six Batch 02B skills above. Batch 03 skills remain untouched. Migration must keep every skill guarded, preserve raw citations, preserve unresolved local documents, and avoid any production_ready promotion.
