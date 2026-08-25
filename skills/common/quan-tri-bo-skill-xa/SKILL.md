# quan-tri-bo-skill-xa

Thanh phan quan tri trung tam cua thu vien Commune AI Skills.

## Pham vi

- Inventory toan bo skill tu `skills/<group>/<skill-id>/`.
- Kiem tra version, manifest, references va dependency.
- Doi chieu can cu phap ly voi Legal Registry.
- Phat hien van ban `expired`, `superseded`, `pending_verification`, `unknown` hoac chua co trong registry.
- Phat hien skill qua han ra soat phap ly theo `last_verified`.
- Xuat bao cao audit dinh ky vao `reports/legal-audit/YYYY-MM-DD.md`.

## Nguyen tac an toan

- Khong tu dong sua can cu phap ly.
- Khong tu suy dien van ban thay the.
- Neu chua co bang chung dang tin cay, bao cao trang thai `pending_verification` hoac `unknown`.

## Lenh

Tu root repository:

```bash
python scripts/commune_skills.py --repo . inventory
python scripts/commune_skills.py --repo . validate
python scripts/commune_skills.py --repo . legal-audit
```

PowerShell wrapper:

```powershell
./scripts/commune-skills.ps1 inventory
./scripts/commune-skills.ps1 validate
./scripts/commune-skills.ps1 legal-audit
```
