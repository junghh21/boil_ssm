# boil_ssm

BOIL / KOLD 일봉 데이터 및 상태공간(SSM) 연구 저장소.

## 데이터 (`data/`)
- `boil_daily.csv`: BOIL 전체 일봉 (`2011-10-06` ~ `2026-12-11`, `3,818`거래일, Yahoo Finance 수정종가 포함)
- `kold_daily.csv`: KOLD 전체 일봉 (`2011-10-06` ~ `2026-12-11`, `3,818`거래일, Yahoo Finance 수정종가 포함)
- `boil_toss_daily.csv`: NucBox Toss 1분봉 파케이(`BOIL.parquet`) 일별 집계 (`2021-12-01` ~ `2026-12-11`, `1,468`일)
- `kold_toss_daily.csv`: NucBox Toss 1분봉 파케이(`KOLD.parquet`) 일별 집계 (`2022-05-26` ~ `2026-12-11`, `1,346`일)

## 데이터 갱신
```bash
python scripts/fetch_daily.py
```
