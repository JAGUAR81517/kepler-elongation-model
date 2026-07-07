# Kepler Elongation Model

케플러 궤도 모델과 수치해석 기법을 이용하여 내행성(수성, 금성)의 최대 이각(Maximum Elongation)을 계산하는 프로젝트입니다.

## Project Overview

교과서에서 학습한 내행성의 최대 이각 개념에 흥미를 느껴, 케플러 궤도 요소를 이용하여 실제 행성의 공전 운동을 모델링하고 최대 이각을 수치적으로 계산하는 프로그램을 구현하였습니다.

본 프로젝트는 다음 과정을 기반으로 합니다.

* 평균근점이각(Mean Anomaly) 계산
* 뉴턴-랩슨 방법을 이용한 편심이각(Eccentric Anomaly) 계산
* 진근점이각(True Anomaly) 계산
* 케플러 궤도 요소를 이용한 3차원 위치 벡터 계산
* 지구 기준 태양-행성 벡터를 이용한 이각 계산
* 시간 구간 탐색을 통한 최대 이각 탐색

## Features

* 수성 및 금성의 공전 궤도 계산
* 3차원 케플러 궤도 모델 구현
* 뉴턴-랩슨 방법 기반 케플러 방정식 풀이
* 최대 이각 자동 탐색
* 벡터 연산 기반 이각 계산

## Results

프로그램 실행 결과 다음과 같은 최대 이각이 계산되었습니다.

| Planet  | Maximum Elongation |
| ------- | ------------------ |
| Venus   | 47.312418°         |
| Mercury | 27.829141°         |

이는 일반적으로 알려진 값인 금성 약 48°, 수성 약 28°와 매우 유사한 결과입니다.

## Mathematical Background

본 프로젝트에서는 다음 수학 및 물리 개념을 활용하였습니다.

* 케플러 법칙
* 케플러 방정식
* 뉴턴-랩슨 방법
* 벡터 내적
* 회전 행렬
* 수치해석
* 최적화 및 최대값 탐색

## Requirements

```bash
pip install numpy
```

## Run

```bash
python main.py
```

## References

* Murray, C. D., & Dermott, S. F., *Solar System Dynamics*, Cambridge University Press, 1999.
* Danby, J. M. A., *Fundamentals of Celestial Mechanics*, Willmann-Bell, 1992.
* Vallado, D. A., *Fundamentals of Astrodynamics and Applications*, 4th Edition, Microcosm Press, 2013.
* NASA JPL Planetary Fact Sheet.
