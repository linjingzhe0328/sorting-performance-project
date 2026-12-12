# Sorting Performance Project

고급알고리즘 개인 프로젝트

## 1. 프로젝트 소개

데이터의 개수와 정렬 상태에 따른 세 가지 정렬 알고리즘의 실행 시간과 추가 메모리 사용량을 비교하는 프로젝트이다.

## 2. 비교 알고리즘

- Insertion Sort (삽입 정렬)
- Merge Sort (병합 정렬)
- LSD Radix Sort (기수 정렬)

## 3. 실험 환경

- GitHub Codespaces
- Ubuntu 24.04.5 LTS
- AMD EPYC 7763 64-Core Processor (2 vCPU)
- Python 3.14.2

## 4. 실험 조건

- 데이터 개수: 100, 1,000, 10,000
- 데이터 범위: 0 ~ 99,999
- 입력 상태: 무작위, 오름차순, 내림차순
- 난수 시드: 42
- 반복 횟수: 실행 시간 5회, 메모리 5회
- 측정 기준: 중앙값
- 전체 실험 조건: 27개

입력 데이터는 benchmark.py에서 자동으로 생성된다.

## 5. 실행 방법

Python 3 환경에서 저장소의 루트 디렉터리로 이동한 후 다음 명령어를 실행한다.

```bash
python3 benchmark.py
```

Python 표준 라이브러리만 사용하므로 추가 패키지 설치가 필요하지 않다.

## 6. 실험 결과

실행이 완료되면 results.csv 파일이 생성된다.
기존 results.csv 파일은 실행 시 덮어쓰기 된다.

- size: 데이터 개수
- input_order: 입력 상태
- algorithm: 정렬 알고리즘
- time_ms: 실행 시간 (ms)
- peak_kib: 최대 추가 메모리 사용량 (KiB)

모든 정렬 결과는 Python의 sorted() 함수로 얻은 결과와 비교하여 정확성을 검사한다.

실행 환경에 따라 측정값에 차이가 발생할 수 있다.

## 7. 파일 구성

- benchmark.py: 정렬 알고리즘 구현 및 실험 코드
- results.csv: 실험 결과
- README.md: 프로젝트 설명 및 실행 방법