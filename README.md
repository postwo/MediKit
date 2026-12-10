<div align="center">

 🏭 MediKit 

**병원 맞춤형 의료 키트 피킹 · 포장 공정을 Unity에서 재현하는 시뮬레이션**

주문 CSV를 읽어 키트를 만들고, 로봇이 구성품을 담아 검사 · 포장 · 라벨 · 하역까지 한 셀 안에서 처리합니다.

</div>

**프로젝트 기간 · 2026년 10월 27일 ~ 2026년 11월 5일**

> **주문을 받아 키트를 담고, 검사하고, 포장해 하역장까지 보내는 공정 전체를 하나의 가상 셀에서 재현합니다.**

주문 CSV(순번, 병원명, 키트 코드, 수량)를 읽어 키트(**EM / BL / DX**) 단위로 풀고, 로봇암 A(FR5)가 자재 선반에서 구성품을 집어 키트 박스에 담습니다. 박스는 컨베이어로 이동해 **슬롯 크롭 CNN 검사**를 받고, 정상 박스는 로봇암 B(UR3)의 뚜껑 덮기와 라벨 부착을 거쳐 AGV가 하역장으로 옮깁니다. 불량 박스는 푸셔가 밀어 불량 박스에 모읍니다.

🎬 시연 영상

주문을 받아 키팅, 검사, 팩킹, 하역까지 한 셀을 처리하는 과정입니다. 오른쪽 대시보드에서 공정 현황과 재고를 함께 볼 수 있습니다.

<p align="center">
  <img src="docs/images/demo.gif" alt="MediKit Twin 시연 (미리보기)" width="720" />
</p>

🎬 [시연 영상 전체 보기 (YouTube)](https://www.youtube.com/watch?v=0DOmODBqz7Q)

---

<details>
<summary><strong>프로젝트 목차</strong></summary>

- [1. 프로젝트 개요](#1-프로젝트-개요)
- [2. 팀 구성 및 역할](#2-팀-구성-및-역할)
- [3. 운영 시나리오](#3-운영-시나리오)
- [4. 기능 요구사항 (Functional Requirements)](#4-기능-요구사항-functional-requirements)
- [5. 비기능 요구사항 (Non-Functional Requirements)](#5-비기능-요구사항-non-functional-requirements)
- [6. 시스템 구조](#6-시스템-구조)
- [7. 시뮬레이션 셀 구성](#7-시뮬레이션-셀-구성)
- [8. 시퀀스 다이어그램](#8-시퀀스-다이어그램)
- [9. 핵심 기술과 문제 해결](#9-핵심-기술과-문제-해결)
- [10. 검사 CNN](#10-검사-cnn)
- [11. 구현 결과와 검증](#11-구현-결과와-검증)
- [12. 현재 한계와 확장 목표](#12-현재-한계와-확장-목표)
- [13. 프로젝트 타임라인](#13-프로젝트-타임라인)
- [14. 소스 구성](#14-소스-구성)
- [15. 프로젝트 기술 스택](#15-프로젝트-기술-스택)
- [16. 빠른 시작](#16-빠른-시작)
- [17. 문서](#17-문서)

</details>

## 1. 프로젝트 개요

### 프로젝트 소개

병원마다 필요한 의료 키트(응급 EM, 채혈 BL, 진단 DX)는 구성품과 박스 크기가 다릅니다. MediKit은 **주문 → 키팅 → 검사 → 불량 분리 → 포장 · 라벨 → 하역**으로 이어지는 의료 키트 포장 공정 전체를 Unity 가상 셀로 재현하고, 비전 검사에 쓰는 CNN까지 시뮬레이션 안에서 학습 · 추론 · 평가합니다.

### 개발 목표

- **주문 처리** : CSV 주문을 키트 단위로 풀고, 재고가 모자라면 주문을 보류했다가 보충 후 맨 앞에서 재개합니다.
- **재고 관리** : 자재 선반 12칸의 재고를 세고, 소진되면 30초 뒤 자동 보충합니다.
- **키팅** : 이동 베이스 위의 로봇암 A(FR5)가 선반에서 집어 키트 박스 슬롯에 배치합니다.
- **CNN 검사** : 슬롯별 크롭을 빈 슬롯 또는 구성품 12종으로 분류하고 박스 단위로 정상/불량을 판정합니다.
- **불량 배출** : 불량 박스를 푸셔가 밀어 불량 박스(RejectBin)에 모읍니다.
- **팩킹 · 라벨** : 로봇암 B(UR3)가 뚜껑을 덮고, 뚜껑이 닫히면 키트 라벨을 자동 표시합니다.
- **하역** : AGV가 컨베이어 끝의 박스를 집어 하역장의 키트별 구역에 내려놓습니다.
- **대시보드** : 공정 현황, 주문, 재고, 로그, 배속, 카메라 패널을 제공합니다.

### 운영 환경

<table>
<thead>
<tr><th align="left">항목</th><th align="left">내용</th></tr>
</thead>
<tbody><tr><td align="left">목적</td><td align="left">의료 키트 포장 공정 전체를 가상 셀로 재현하고 검사 CNN까지 시험</td></tr></tbody>
<tbody><tr><td align="left">엔진</td><td align="left">Unity 6000.6.0f1, URP 17.6</td></tr></tbody>
<tbody><tr><td align="left">로봇</td><td align="left">로봇암 A(FR5), 로봇암 B(UR3), 하역 AGV</td></tr></tbody>
<tbody><tr><td align="left">검사</td><td align="left">슬롯 크롭 CNN(ONNX, Sentis 추론) + 규칙 판정</td></tr></tbody>
<tbody><tr><td align="left">팀</td><td align="left">AURIX Robotics (2인)</td></tr></tbody>
<tbody><tr><td align="left">요구사항</td><td align="left"><a href="docs/AURIX_SRS.docx">AURIX_SRS.docx</a> — 코드와 문서의 <code>FR-xx</code>, <code>NFR-xx</code>는 이 SRS의 ID</td></tr></tbody>
</table>

## 2. 팀 구성 및 역할

<table>
<thead>
<tr><th align="center">담⁠당⁠자</th><th align="center">담당 파트</th><th align="left">주요 기여</th></tr>
</thead>
<tbody><tr><td align="center">도⁠희⁠정</td><td align="center">검⁠사 · 불⁠량 배⁠출 ·<br>팩⁠킹 · 하⁠역</td><td align="left">• <strong>설⁠계</strong> : C⁠e⁠l⁠l⁠E⁠v⁠e⁠n⁠t⁠s 공⁠통 규⁠칙⁠, 키⁠트 레⁠시⁠피<br>• <strong>비⁠전 검⁠사</strong> : 검⁠사 카⁠메⁠라⁠, 합⁠성 이⁠미⁠지⁠로 C⁠N⁠N 학⁠습<br>• <strong>불⁠량 배⁠출</strong> : 푸⁠셔 · 불⁠량 박⁠스<br>• <strong>팩⁠킹 · 하⁠역</strong> : 로⁠봇⁠암 B⁠(⁠U⁠R⁠3⁠) 뚜⁠껑 덮⁠기 · 실⁠패 처⁠리⁠, 하⁠역 A⁠G⁠V · 키⁠트⁠별 적⁠재 구⁠역</td></tr></tbody>
<tbody><tr><td align="center">최⁠치⁠언</td><td align="center">주⁠문 · 키⁠팅 ·<br>컨⁠베⁠이⁠어 · 대⁠시⁠보⁠드</td><td align="left">• <strong>주⁠문</strong> : 주⁠문 C⁠S⁠V → 키⁠트 목⁠록 변⁠환<br>• <strong>키⁠팅</strong> : 로⁠봇⁠암 A⁠(⁠F⁠R⁠5⁠) 피⁠킹 (⁠I⁠K · 집⁠기 · 놓⁠기 · 이⁠동 베⁠이⁠스⁠)<br>• <strong>설⁠비</strong> : 컨⁠베⁠이⁠어 · 속⁠도 조⁠절⁠, 라⁠벨 설⁠비<br>• <strong>관⁠제 · 시⁠험</strong> : 공⁠정 대⁠시⁠보⁠드⁠, 시⁠뮬⁠레⁠이⁠션 배⁠속⁠, 전⁠체 공⁠정 시⁠험</td></tr></tbody>
</table>

## 3. 운영 시나리오

### Scenario 1. 정상 키트 처리 (주문 → 출하)

1. 운영자가 **주문 CSV를 적용**한다.
2. 주문 관리가 주문을 **키트 단위로 풀고 레시피(EM · BL · DX)를 적용**한다.
3. 로봇암 A가 **레시피 순서대로 선반의 구성품을 집어 박스 슬롯에 배치**한다.
4. 컨베이어가 박스를 **검사 구역으로 이송**하고, 검사가 **CNN으로 정상 판정**한다.
5. 로봇암 B가 **박스 크기에 맞는 뚜껑을 덮고**, 라벨 설비가 **병원명 · 로트번호를 표시**한다.
6. AGV가 컨베이어 끝의 박스를 **하역장 키트별 구역에 내려놓고** 대시보드 지표가 갱신된다.

### Scenario 2. 불량 키트 배출

1. 로봇암 A가 **설정된 규칙에 따라 구성품 1개를 집지 않는다.** (누락 발생 규칙)
2. 검사가 레시피와 맞지 않는 슬롯을 찾아 **불량으로 판정**한다.
3. 푸셔가 박스를 **불량 박스로 밀어내고**, 컨베이어는 **다음 박스를 보낸다.**
4. 불량 박스가 정원이 차면 **비워지고** 누적 불량 수가 대시보드에 표시된다.

### Scenario 3. 재고 소진과 주문 보류 · 재개

1. 꺼낼 구성품의 **선반 재고가 0**이 된다.
2. 주문 관리가 **그 주문을 보류하고 반쯤 담긴 박스를 제거**한 뒤 **다음 주문을 처리**한다.
3. 30초(시뮬레이션 시간) 뒤 **재고가 자동 보충**된다.
4. 보류 주문이 **대기열 맨 앞에서 재개**된다. 같은 주문이 3번 보류되면 경고를 낸다.

## 4. 기능 요구사항 (Functional Requirements)

[AURIX_SRS.docx](docs/AURIX_SRS.docx) v1.3 기준입니다. Must · Should · Could는 우선순위입니다.

<details>
<summary><strong>기능 요구사항 18개 펼쳐보기</strong></summary>

<table>
<thead>
<tr><th align="left">ID</th><th align="left">기능 요구사항</th><th align="left">우선순위</th></tr>
</thead>
<tbody><tr><td align="left">FR-01</td><td align="left">시스템은 시작할 때 주문 파일의 주문을 순번대로 읽어 대기열에 등록해야 한다.</td><td align="left">Must</td></tr></tbody>
<tbody><tr><td align="left">FR-02</td><td align="left">시스템은 주문의 키트 코드에 맞는 레시피를 적용해야 한다.</td><td align="left">Must</td></tr></tbody>
<tbody><tr><td align="left">FR-03</td><td align="left">로봇암 A는 레시피 순서대로 자재 선반의 구성품을 집어 지그 위 박스의 슬롯에 배치해야 한다.</td><td align="left">Must</td></tr></tbody>
<tbody><tr><td align="left">FR-04</td><td align="left">로봇암 A는 피킹할 때 설정된 규칙에 따라 구성품 1개를 집지 않아야 한다.</td><td align="left">Must</td></tr></tbody>
<tbody><tr><td align="left">FR-05</td><td align="left">컨베이어는 키팅이 끝난 박스를 검사 구역, 팩킹 구역, 컨베이어 끝으로 차례로 옮겨야 한다.</td><td align="left">Must</td></tr></tbody>
<tbody><tr><td align="left">FR-06</td><td align="left">시스템은 슬롯 감지 센서로 만든 구성품 목록을 레시피와 대조해 정상 또는 불량(누락, 오구성)으로 판정해야 한다.</td><td align="left">Must</td></tr></tbody>
<tbody><tr><td align="left">FR-07</td><td align="left">시스템은 검사 카메라 이미지에서 슬롯 위치를 잘라 CNN 모델로 슬롯별 구성품을 분류하고, 레시피와 대조해 정상 또는 불량으로 판정하는 것이 좋다.</td><td align="left">Should</td></tr></tbody>
<tbody><tr><td align="left">FR-08</td><td align="left">데이터 생성기는 조건을 랜덤화한 슬롯 크롭 이미지와 슬롯별 정답 라벨을 자동으로 저장하는 것이 좋다.</td><td align="left">Should</td></tr></tbody>
<tbody><tr><td align="left">FR-09</td><td align="left">판정이 불량이면 푸셔는 박스를 불량 박스로 밀어내야 하고, 불량 박스는 정원이 차면 비워져야 한다.</td><td align="left">Must</td></tr></tbody>
<tbody><tr><td align="left">FR-10</td><td align="left">로봇암 B는 팩킹 구역에 도착한 양품 박스에 뚜껑을 덮어야 한다.</td><td align="left">Must</td></tr></tbody>
<tbody><tr><td align="left">FR-11</td><td align="left">시스템은 뚜껑이 박스에 닫히는 순간 병원명과 로트번호 라벨을 박스에 표시해야 한다.</td><td align="left">Must</td></tr></tbody>
<tbody><tr><td align="left">FR-12</td><td align="left">하역 로봇은 컨베이어 끝의 완성 박스를 집어 AGV 경로를 따라 하역장에 내려놓아야 한다.</td><td align="left">Must</td></tr></tbody>
<tbody><tr><td align="left">FR-13</td><td align="left">자재 선반의 재고가 0이 되면 시스템은 해당 주문을 보류하고, 재고가 보충되면 보류 주문을 다시 시작해야 한다.</td><td align="left">Must</td></tr></tbody>
<tbody><tr><td align="left">FR-14</td><td align="left">시스템은 시간당 출하량, 주문 리드타임, 누락률, 선반별 재고, 설비 상태를 화면에 표시해야 한다.</td><td align="left">Must</td></tr></tbody>
<tbody><tr><td align="left">FR-15</td><td align="left">운영자는 시뮬레이션 속도를 0.5배, 1배, 2배, 4배 중에서 바꿀 수 있어야 한다.</td><td align="left">Must</td></tr></tbody>
<tbody><tr><td align="left">FR-16</td><td align="left">시스템은 키트 종류가 다른 주문을 멈추지 않고 연속으로 처리해야 한다.</td><td align="left">Must</td></tr></tbody>
<tbody><tr><td align="left">FR-17</td><td align="left">Unity 로봇암 A는 ROS 2 노드가 보낸 관절 목표값으로 움직일 수 있다.</td><td align="left">Could</td></tr></tbody>
<tbody><tr><td align="left">FR-18</td><td align="left">Unity는 로봇암 A의 관절 상태를 ROS 2 토픽으로 발행할 수 있다.</td><td align="left">Could</td></tr></tbody>
</table>

</details>

## 5. 비기능 요구사항 (Non-Functional Requirements)

<details>
<summary><strong>비기능 요구사항 8개 펼쳐보기</strong></summary>

<table>
<thead>
<tr><th align="left">ID</th><th align="left">구분</th><th align="left">항목</th><th align="left">기준</th></tr>
</thead>
<tbody><tr><td align="left">NFR-01</td><td align="left">성능</td><td align="left">시뮬레이션 프레임 속도</td><td align="left">시연 PC 1배속 실행 중 평균 30 FPS 이상</td></tr></tbody>
<tbody><tr><td align="left">NFR-02</td><td align="left">성능</td><td align="left">ML 추론 시간</td><td align="left">검사 1회 추론 200ms 이내</td></tr></tbody>
<tbody><tr><td align="left">NFR-03</td><td align="left">성능</td><td align="left">대시보드 갱신 주기</td><td align="left">1초 이내</td></tr></tbody>
<tbody><tr><td align="left">NFR-04</td><td align="left">정확도</td><td align="left">ML 구성품 판정 성능</td><td align="left">정상 · 불량 반반 테스트 세트에서 키트 판정 정확도 90% 이상, 불량 재현율 90% 이상</td></tr></tbody>
<tbody><tr><td align="left">NFR-05</td><td align="left">신뢰성</td><td align="left">연속 운전 안정성</td><td align="left">3종 혼합 키트 20개(재고 소진 1회 포함) 연속 실행 중 멈춤(교착) 0회</td></tr></tbody>
<tbody><tr><td align="left">NFR-06</td><td align="left">재현성</td><td align="left">같은 시드의 결과 일치</td><td align="left">같은 랜덤 시드로 2회 실행 시 누락 발생 키트가 같음</td></tr></tbody>
<tbody><tr><td align="left">NFR-07</td><td align="left">유지보수성</td><td align="left">키트 종류 추가</td><td align="left">레시피 파일 1개 추가로 가능, 스크립트 수정 0줄</td></tr></tbody>
<tbody><tr><td align="left">NFR-08</td><td align="left">호환성</td><td align="left">실행 환경</td><td align="left">Windows 10/11 64비트, Unity 에디터 Play와 빌드 실행 모두 동작</td></tr></tbody>
</table>

</details>

## 6. 시스템 구조

### 공정 흐름도

<p align="center">
  <img src="docs/AURIX_%EA%B3%B5%EC%A0%95%ED%9D%90%EB%A6%84%EB%8F%84.png" alt="MediKit Twin 공정 흐름도" width="100%" />
</p>

```text
주문(CSV) → 키팅(로봇암 A) → 컨베이어 → 검사(CNN) ─정상→ 팩킹(로봇암 B, 뚜껑) → 라벨 → 컨베이어 끝 → 하역(AGV) → 하역장
                                              └─불량→ 푸셔 → 불량 박스(RejectBin)
```

### 설계 규칙

- **신호로만 소통** : 설비끼리 직접 참조하지 않고 `CellEvents`의 신호(`KitReady`, `AtInspection`, `InspectionResult`, `KitShipped` 등)로만 주고받습니다. 신호 목록은 [INTERFACES.md](docs/INTERFACES.md)에 있습니다.
- **시뮬레이션 시간** : 시간은 모두 `SimClock`(배속 반영)을 따릅니다. 예외는 설비 주기 통지입니다.
- **판정의 단일 출처** : 키트 판정 결과의 출처는 `KitData.Verdict` 하나입니다.
- **재현성** : 같은 시드와 같은 주문 파일은 같은 결과를 냅니다(NFR-06).

<details>
<summary><strong>공정 내부도 · 클래스 다이어그램 · ROS 2 토픽 설계</strong></summary>

<p align="center">
  <img src="docs/AURIX_%EA%B3%B5%EC%A0%95%EB%82%B4%EB%B6%80%EB%8F%84.png" alt="공정 내부도" width="100%" />
</p>

<p align="center">
  <a href="docs/CLASS_DIAGRAM.png"><img src="docs/CLASS_DIAGRAM.png" alt="클래스 다이어그램" width="100%" /></a>
</p>
<p align="center"><sub>클래스 다이어그램은 글자가 작습니다. 그림을 누르면 원본 크기로 열립니다.</sub></p>

**ROS 2 토픽 설계** (팀 문서 「AURIX ROS2 토픽 설계 V3」 기준)

<table>
<thead>
<tr><th align="left">장비</th><th align="left">구분</th><th align="left">토픽</th><th align="left">메시지 타입</th><th align="left">보내는 쪽 → 받는 쪽</th><th align="left">주기</th><th align="left">용도</th></tr>
</thead>
<tbody><tr><td align="left">로봇암 A</td><td align="left">목표</td><td align="left"><code>/arm_a/goal</code></td><td align="left">std_msgs/String (JSON)</td><td align="left">RosArmMover(Unity) → arm_commander</td><td align="left">이동 지시마다</td><td align="left">갈 자세 이름 (예: SHELF_A1, SLOT_2)</td></tr></tbody>
<tbody><tr><td align="left">로봇암 A</td><td align="left">명령</td><td align="left"><code>/arm_a/joint_command</code></td><td align="left">sensor_msgs/JointState</td><td align="left">arm_commander → RosArmTarget(Unity)</td><td align="left">실제 시간 20Hz, 이동 중</td><td align="left">목표 관절 각도 6개 (rad), FR-17</td></tr></tbody>
<tbody><tr><td align="left">로봇암 A</td><td align="left">상태</td><td align="left"><code>/arm_a/joint_states</code></td><td align="left">sensor_msgs/JointState</td><td align="left">JointStatePublisher(Unity) → arm_commander</td><td align="left">실제 시간 20Hz, 항상</td><td align="left">현재 관절 각도 6개 (rad), FR-18</td></tr></tbody>
<tbody><tr><td align="left">로봇암 A</td><td align="left">결과</td><td align="left"><code>/arm_a/result</code></td><td align="left">std_msgs/String (JSON)</td><td align="left">arm_commander → RosArmMover(Unity)</td><td align="left">도착 · 실패 시</td><td align="left">arrived 또는 timeout</td></tr></tbody>
<tbody><tr><td align="left">로봇암 B</td><td align="left">목표</td><td align="left"><code>/arm_b/goal</code></td><td align="left">std_msgs/String (JSON)</td><td align="left">RosArmMover(Unity) → arm_commander</td><td align="left">이동 지시마다</td><td align="left">갈 자세 이름 (예: LID_SUPPLY, LID_PLACE)</td></tr></tbody>
<tbody><tr><td align="left">로봇암 B</td><td align="left">명령</td><td align="left"><code>/arm_b/joint_command</code></td><td align="left">sensor_msgs/JointState</td><td align="left">arm_commander → RosArmTarget(Unity)</td><td align="left">실제 시간 20Hz, 이동 중</td><td align="left">목표 관절 각도 (rad)</td></tr></tbody>
<tbody><tr><td align="left">로봇암 B</td><td align="left">상태</td><td align="left"><code>/arm_b/joint_states</code></td><td align="left">sensor_msgs/JointState</td><td align="left">JointStatePublisher(Unity) → arm_commander</td><td align="left">실제 시간 20Hz, 항상</td><td align="left">현재 관절 각도 (rad)</td></tr></tbody>
<tbody><tr><td align="left">로봇암 B</td><td align="left">결과</td><td align="left"><code>/arm_b/result</code></td><td align="left">std_msgs/String (JSON)</td><td align="left">arm_commander → RosArmMover(Unity)</td><td align="left">도착 · 실패 시</td><td align="left">arrived 또는 timeout</td></tr></tbody>
<tbody><tr><td align="left">하역 AGV</td><td align="left">목표</td><td align="left"><code>/agv/goal</code></td><td align="left">geometry_msgs/PoseStamped</td><td align="left">RosDriveMover(Unity) → agv_driver</td><td align="left">경로점마다</td><td align="left">다음 경로점의 위치 · 방향</td></tr></tbody>
<tbody><tr><td align="left">하역 AGV</td><td align="left">명령</td><td align="left"><code>/agv/cmd_vel</code></td><td align="left">geometry_msgs/Twist</td><td align="left">agv_driver → RosDriveMover(Unity)</td><td align="left">실제 시간 20Hz, 이동 중</td><td align="left">전진 속도(m/s) · 회전 속도(rad/s)</td></tr></tbody>
<tbody><tr><td align="left">하역 AGV</td><td align="left">상태</td><td align="left"><code>/agv/odom</code></td><td align="left">nav_msgs/Odometry</td><td align="left">AgvOdomPublisher(Unity) → agv_driver</td><td align="left">실제 시간 20Hz, 항상</td><td align="left">현재 위치 · 방향 · 속도</td></tr></tbody>
<tbody><tr><td align="left">하역 AGV</td><td align="left">결과</td><td align="left"><code>/agv/result</code></td><td align="left">std_msgs/String (JSON)</td><td align="left">agv_driver → RosDriveMover(Unity)</td><td align="left">도착 · 실패 시</td><td align="left">arrived 또는 timeout</td></tr></tbody>
<tbody><tr><td align="left">하역 AGV</td><td align="left">정지</td><td align="left"><code>/agv/stop</code></td><td align="left">std_msgs/Bool</td><td align="left">RosDriveMover(Unity) → agv_driver</td><td align="left">정지 · 재개 시</td><td align="left">true = 즉시 정지 (대시보드 비상정지, Fault), false = 재개. LIMO 실물 안전용</td></tr></tbody>
<tbody><tr><td align="left">하역 AGV</td><td align="left">센서 (선택)</td><td align="left"><code>/agv/scan</code></td><td align="left">sensor_msgs/LaserScan</td><td align="left">AgvScanPublisher(Unity) 또는 LIMO 라이다 → agv_driver</td><td align="left">실제 시간 10Hz</td><td align="left">앞쪽 0.3m 안에 물체가 있으면 멈춤. 시뮬레이션과 실물이 같은 안전 로직을 씀</td></tr></tbody>
</table>

</details>

## 7. 시뮬레이션 셀 구성

<p align="center">
  <img src="docs/images/cell_overview.png" alt="MediKit Twin Unity 셀 구성" width="100%" />
</p>

Unity 셀 전체 모습입니다. 키팅 → 비전 검사 → 불량 분리 → 뚜껑 덮기 → AGV 하역 순으로 컨베이어를 따라 진행합니다.

<table>
<thead>
<tr><th align="left">공정</th><th align="left">하는 일</th><th align="left">주요 코드</th></tr>
</thead>
<tbody><tr><td align="left">주문</td><td align="left">CSV를 읽어 키트 단위로 풀고, 재고가 모자라면 주문을 보류</td><td align="left"><code>Scripts/Orders</code>, <code>Scripts/Recipes</code></td></tr></tbody>
<tbody><tr><td align="left">재고</td><td align="left">자재 선반 12칸의 재고를 셈</td><td align="left"><code>Scripts/Inventory</code></td></tr></tbody>
<tbody><tr><td align="left">키팅</td><td align="left">로봇암 A(FR5)가 선반에서 집어 키트 박스 슬롯에 놓음</td><td align="left"><code>Scripts/ArmA</code>, <code>Scripts/Mobile</code></td></tr></tbody>
<tbody><tr><td align="left">컨베이어</td><td align="left">박스를 검사, 팩킹, 끝 구간으로 이동</td><td align="left"><code>Scripts/Conveyor</code></td></tr></tbody>
<tbody><tr><td align="left">검사</td><td align="left">슬롯별 크롭을 CNN으로 분류해 정상/불량 판정(규칙 판정도 지원)</td><td align="left"><code>Scripts/Inspection</code>, <code>Scripts/ML</code></td></tr></tbody>
<tbody><tr><td align="left">푸셔</td><td align="left">불량 박스를 밀어 불량 박스에 넣음</td><td align="left"><code>Scripts/Pusher</code></td></tr></tbody>
<tbody><tr><td align="left">팩킹</td><td align="left">로봇암 B(UR3)가 뚜껑을 집어 덮음</td><td align="left"><code>Scripts/ArmB</code></td></tr></tbody>
<tbody><tr><td align="left">라벨</td><td align="left">뚜껑에 키트 라벨을 붙임</td><td align="left"><code>Scripts/Label</code></td></tr></tbody>
<tbody><tr><td align="left">하역</td><td align="left">AGV가 박스를 하역장의 키트별 구역(EM, BL, DX)에 내려놓음</td><td align="left"><code>Scripts/Unloader</code></td></tr></tbody>
<tbody><tr><td align="left">대시보드</td><td align="left">공정 현황, 주문, 재고, 로그, 배속, 카메라 패널</td><td align="left"><code>Scripts/Dashboard</code>, <code>Scripts/Demo</code></td></tr></tbody>
</table>

<table>
<thead><tr><th width="50%">키팅 (로봇암 A)</th><th width="50%">검사 슬롯</th></tr></thead>
<tbody><tr>
<td align="center"><img src="docs/images/kitting_arm_a.png" alt="로봇암 A 키팅" width="100%" /></td>
<td align="center"><img src="docs/images/inspection_slot_crop.png" alt="키트 박스 슬롯 검사 화면" height="260" /></td>
</tr></tbody>
<tbody><tr><td>선반에서 구성품을 집어 지그 위 키트 박스 슬롯에 담습니다.</td><td>키트 박스 슬롯을 크롭해 CNN으로 정상 · 불량을 판정합니다.</td></tr></tbody>
<tbody><tr><th>불량 배출 (푸셔)</th><th>하역 (AGV)</th></tr></tbody>
<tbody><tr>
<td align="center"><img src="docs/images/pusher_reject_bin.png" alt="푸셔와 불량 박스" width="100%" /></td>
<td align="center"><img src="docs/images/unloading_agv.png" alt="하역 AGV와 하역장" width="100%" /></td>
</tr></tbody>
<tbody><tr><td>불량 키트를 컨베이어 밖 불량 박스로 밀어 분리합니다.</td><td>컨베이어 끝에서 박스를 집어 경로를 따라 하역장으로 이동합니다.</td></tr></tbody>
</table>

### 자재 선반 배치

<table>
<thead>
<tr><th align="left">행</th><th align="left">키트</th><th align="left">박스</th><th align="left">1</th><th align="left">2</th><th align="left">3</th><th align="left">4</th></tr>
</thead>
<tbody><tr><td align="left">A</td><td align="left">EM</td><td align="left">L</td><td align="left">gauze</td><td align="left">bandage</td><td align="left">antiseptic</td><td align="left">gloves</td></tr></tbody>
<tbody><tr><td align="left">B</td><td align="left">BL</td><td align="left">M</td><td align="left">blood_tube</td><td align="left">needle</td><td align="left">alcohol_pad</td><td align="left">tourniquet</td></tr></tbody>
<tbody><tr><td align="left">C</td><td align="left">DX</td><td align="left">M</td><td align="left">swab</td><td align="left">buffer_vial</td><td align="left">test_cassette</td><td align="left">sample_bag</td></tr></tbody>
</table>

## 8. 시퀀스 다이어그램

운영 시나리오에서 설비 사이에 오가는 `CellEvents` 신호와 작업 순서를 나타낸 다이어그램입니다.

<details>
<summary><strong>Scenario 1. 정상 키트 처리 (주문 → 출하)</strong></summary>

<p align="center">
  <img src="docs/images/sequence/scenario1_normal_kit.png" alt="Scenario 1. 정상 키트 처리 시퀀스 다이어그램" width="100%" />
</p>

</details>

<details>
<summary><strong>Scenario 2. 불량 키트 배출</strong></summary>

<p align="center">
  <img src="docs/images/sequence/scenario2_reject.png" alt="Scenario 2. 불량 키트 배출 시퀀스 다이어그램" width="100%" />
</p>

</details>

<details>
<summary><strong>Scenario 3. 재고 소진과 주문 보류 · 재개</strong></summary>

<p align="center">
  <img src="docs/images/sequence/scenario3_stock_hold.png" alt="Scenario 3. 재고 소진과 주문 보류 · 재개 시퀀스 다이어그램" width="100%" />
</p>

</details>

## 9. 핵심 기술과 문제 해결

<table>
<thead>
<tr><th align="left">과제 · 문제</th><th align="left">적용 기술 · 해결</th><th align="left">의미</th></tr>
</thead>
<tbody><tr><td align="left">설비 간 결합</td><td align="left"><code>CellEvents</code> 신호로만 통신, 어셈블리 정의로 의존 방향 강제</td><td align="left">설비를 독립적으로 만들고 시험</td></tr></tbody>
<tbody><tr><td align="left">판정 결과의 일관성</td><td align="left"><code>KitData.Verdict</code> 단일 출처, 검사 코드는 정답 라벨을 읽지 않음</td><td align="left">규칙 판정과 CNN 판정을 같은 형식으로 비교</td></tr></tbody>
<tbody><tr><td align="left">검사 학습 데이터 부족</td><td align="left">Unity 합성 데이터셋 생성기(조건 랜덤화 + 슬롯별 라벨)</td><td align="left">실제 촬영 없이 CNN 학습</td></tr></tbody>
<tbody><tr><td align="left">DX 키트만 계속 불량 판정</td><td align="left">기울어진 자세를 생성 코드에 추가, 실제 크롭 혼합 학습 (<a href="docs/troubleShooting/FR-07_DX_%ED%82%A4%ED%8A%B8%EA%B0%80_%EA%B3%84%EC%86%8D_%EB%B6%88%EB%9F%89%EC%9C%BC%EB%A1%9C_%ED%8C%90%EC%A0%95%EB%90%9C%EB%8B%A4_%EA%B8%B0%EC%9A%B8%EC%96%B4%EC%A7%84_%EC%9E%90%EC%84%B8%EC%99%80_%ED%9D%90%EB%A6%BF%ED%95%9C_%EB%A9%B4%EB%B4%89%EC%9D%84_%ED%95%99%EC%8A%B5%ED%95%98%EC%A7%80_%EB%AA%BB%ED%96%88%EB%8B%A4.md">기록</a>)</td><td align="left">실제 키팅 결과에서도 정상 판정</td></tr></tbody>
<tbody><tr><td align="left">2배속에서 간헐적 집기 Fault</td><td align="left">빈손 판정 기준 0.85 → 0.95 (<a href="docs/troubleShooting/FR-15_2%EB%B0%B0%EC%86%8D_7%ED%82%A4%ED%8A%B8%EC%97%90%EC%84%9C_%EA%B0%80%EB%81%94_%EC%A7%91%EA%B8%B0_Fault_%EB%B9%88%EC%86%90_%ED%8C%90%EC%A0%95_%EA%B8%B0%EC%A4%80_0.85%EA%B0%80_%EC%96%87%EC%9D%80_%EC%B1%84%ED%98%88%EA%B4%80_%EB%8B%AB%ED%9E%98%EA%B3%BC_%EA%B2%B9%EC%B3%A4%EB%8B%A4.md">기록</a>)</td><td align="left">2배속 7키트 7/7 통과 3회 (헤드리스)</td></tr></tbody>
<tbody><tr><td align="left">뚜껑 덮을 때 PhysX 크래시</td><td align="left">충돌 무시 쌍 대신 제외 레이어 사용 (<a href="docs/troubleShooting/FR-10_%EB%AC%BC%EA%B1%B4_%EB%93%A0_%EB%B0%95%EC%8A%A4%EC%97%90_%ED%8C%94_B%EA%B0%80_%EB%9A%9C%EA%BB%91%EC%9D%84_%EB%8D%AE%EC%9D%84_%EB%95%8C_PhysX%EA%B0%80_%EC%A3%BD%EB%8A%94%EB%8B%A4_%EC%B6%A9%EB%8F%8C_%EB%AC%B4%EC%8B%9C_%EC%8C%8D%EC%9D%84_%EB%A7%8E%EC%9D%B4_%EA%B1%B8%EC%96%B4_%EB%91%90%EB%A9%B4_%EB%8B%A4%EB%A5%B8_%ED%8C%94%EC%9D%98_%EA%B5%AC%EB%8F%99_%EC%93%B0%EA%B8%B0%EC%97%90%EC%84%9C_%EC%86%94%EB%B2%84%EA%B0%80_%EC%A3%BD%EB%8A%94%EB%8B%A4.md">기록</a>)</td><td align="left">뚜껑 덮기 시험 4회 크래시 0건</td></tr></tbody>
<tbody><tr><td align="left">쥔 물건이 손에서 처짐</td><td align="left">팔 뿌리 · 베이스 동기화, 보간 해제 (<a href="docs/troubleShooting/FR-03_%ED%8C%94_%EB%BF%8C%EB%A6%AC%EA%B0%80_%EB%B2%A0%EC%9D%B4%EC%8A%A4%EB%B3%B4%EB%8B%A4_%ED%95%9C_%ED%94%84%EB%A0%88%EC%9E%84_%EB%8A%A6%EA%B2%8C_%EA%B7%B8%EB%A0%A4%EC%A0%B8_%EB%B2%8C%EC%96%B4%EC%A7%80%EA%B3%A0_%EA%B3%A0%EC%B9%98%EC%9E%90_%EC%A5%94_%EB%AC%BC%EA%B1%B4%EC%9D%B4_%EC%86%90%EC%97%90%EC%84%9C_%EC%B2%98%EC%A1%8C%EB%8B%A4.md">기록</a>)</td><td align="left">쥔 물건 최대 오차 11.4 → 1.9mm</td></tr></tbody>
<tbody><tr><td align="left">컨베이어 위 박스 속 물건이 따로 놂</td><td align="left">얼릴 때 Rigidbody 보간을 끔 (<a href="docs/troubleShooting/FR-05_%EC%BB%A8%EB%B2%A0%EC%9D%B4%EC%96%B4%EB%A5%BC_%ED%83%80%EB%8A%94_%EB%B0%95%EC%8A%A4%EC%97%90%EC%84%9C_%EC%95%88%EC%9D%98_%EB%AC%BC%EA%B1%B4%EC%9D%B4_%EB%94%B0%EB%A1%9C_%EB%85%BC%EB%8B%A4_Rigidbody_Interpolate%EA%B0%80_%EB%B6%80%EB%AA%A8_%EC%9D%B4%EB%8F%99%EC%9D%84_%EB%8D%AE%EC%96%B4%EC%93%B4%EB%8B%A4.md">기록</a>)</td><td align="left">물건 4개 모두 어긋남 0.0cm</td></tr></tbody>
</table>

관련 기록: [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) (상세 기록은 [`docs/troubleShooting/`](docs/troubleShooting))

## 10. 검사 CNN

슬롯 크롭 하나를 **빈 슬롯 또는 구성품 12종**으로 분류하고, 슬롯 판정을 박스 단위로 올려 정상/불량을 정합니다. 합성 데이터셋은 `Tools > MediKit > Synthetic Dataset (Inspection)`으로 만들고, `MLTraining/train.py`로 학습해 ONNX를 `Assets/_Project/Models/Inspection/`에 넣습니다.

**합성 데이터 생성 → PyTorch 학습 → ONNX 내보내기 → Unity Sentis 추론** 순서로 시뮬레이션 안에서 판정합니다.

<table>
<thead>
<tr><th align="left">평가 (현재 설치 모델 <code>dx_real_0004</code>)</th><th align="left">결과</th></tr>
</thead>
<tbody><tr><td align="left">합성 테스트 박스 정확도 / 불량 재현율 / 정상 오경보</td><td align="left"><strong>0.955 / 0.92 / 0.01</strong> (NFR-04 통과)</td></tr></tbody>
<tbody><tr><td align="left">학습에 쓰지 않은 세션의 실제 크롭 13개 로트</td><td align="left">13/13 통과</td></tr></tbody>
</table>

<details>
<summary><strong>흔들림(위치 · 각도 편차) 측정 기록 보기</strong></summary>

이전 모델(`20261103-111741`)을 씬 검사 구역에서 박스 200개(불량 92)로 측정한 결과입니다.

<table>
<thead>
<tr><th align="left">흔들림 배율</th><th align="left">박스 정확도</th><th align="left">불량 재현율</th><th align="left">정상 오경보율</th><th align="left">NFR-04</th></tr>
</thead>
<tbody><tr><td align="left">0 (흔들림 없음)</td><td align="left">1.000</td><td align="left">1.000</td><td align="left">0.000</td><td align="left">통과</td></tr></tbody>
<tbody><tr><td align="left">1 (학습 범위 끝)</td><td align="left">0.990</td><td align="left">1.000</td><td align="left">0.019</td><td align="left">통과</td></tr></tbody>
<tbody><tr><td align="left">2 (학습 범위 두 배)</td><td align="left">0.825</td><td align="left">0.957</td><td align="left">0.287</td><td align="left">미달</td></tr></tbody>
</table>

학습 범위를 넘으면 불량을 놓치기보다 정상 박스를 불량으로 보는 오경보가 늘어납니다. 자세한 내용은 [MLTraining/README.md](MLTraining/README.md)를 참고하세요.

</details>

## 11. 구현 결과와 검증

<table>
<thead>
<tr><th align="left">구분</th><th align="left">확인 내용</th><th align="left">해석 범위</th></tr>
</thead>
<tbody><tr><td align="left">전체 공정 시험</td><td align="left"><code>FullProcessTests</code> 등 PlayMode 시험으로 주문 → 출하 전 과정 확인</td><td align="left">헤드리스(배치) 실행 기준</td></tr></tbody>
<tbody><tr><td align="left">검사 CNN</td><td align="left">합성 테스트 정확도 0.955 · 재현율 0.92, 실제 크롭 13/13</td><td align="left">실제 크롭 라벨은 레시피 기준</td></tr></tbody>
<tbody><tr><td align="left">모듈 시험</td><td align="left">모듈별 어셈블리(<code>MediKitTwin.*.Tests</code>)로 EditMode · PlayMode 분리</td><td align="left">Unity Test Runner</td></tr></tbody>
<tbody><tr><td align="left">재현성</td><td align="left">같은 시드 · 같은 주문 파일로 같은 결과 (NFR-06)</td><td align="left">시나리오 설정 <code>ScenarioConfig_Default.asset</code></td></tr></tbody>
</table>

시험은 `Window > General > Test Runner`에서 EditMode와 PlayMode로 실행합니다.

## 12. 현재 한계와 확장 목표

<table>
<thead>
<tr><th align="left">현재 확보한 기반</th><th align="left">다음 검증 · 개선 목표</th></tr>
</thead>
<tbody><tr><td align="left">헤드리스 시험 위주의 수정 확인</td><td align="left">에디터 화면에서의 재확인 (트러블슈팅 문서의 &quot;에디터 확인 전&quot; 항목)</td></tr></tbody>
<tbody><tr><td align="left">검사 CNN 재현율 0.92</td><td align="left">재현율 여유 확보 (<code>test_cassette</code>↔<code>gauze</code>, <code>swab</code>↔<code>empty</code> 혼동 개선)</td></tr></tbody>
<tbody><tr><td align="left">학습 범위 안 흔들림에서 NFR-04 통과</td><td align="left">랜덤화 범위를 넓힌 재학습</td></tr></tbody>
<tbody><tr><td align="left">2배속까지 안정 동작</td><td align="left">4배속 재도입 (현재 배속 패널에서 제외)</td></tr></tbody>
<tbody><tr><td align="left">ROS 2 토픽 설계 (FR-17 · 18, 선택)</td><td align="left">ROS 2 관절 명령 · 상태 발행 연동</td></tr></tbody>
</table>

## 13. 프로젝트 타임라인

**프로젝트 기간 [ 2026년 10월 27일 ~ 2026년 11월 5일 ]**

<details>
<summary>단계별 주요 작업</summary>

<table>
<thead>
<tr><th align="left">단계</th><th align="left">주요 작업</th></tr>
</thead>
<tbody><tr><td align="left">1. 준비 · 분석</td><td align="left">주제 선정 · 한 장 기획표, SRS 작성, WBS 작성, 에셋 선정, 저장소 · 프로젝트 세팅</td></tr></tbody>
<tbody><tr><td align="left">2. 설계</td><td align="left">공통 인터페이스 정의, 레시피 3종 · 슬롯 좌표, 공장 배치도 · 씬 레이아웃, ROS 2 토픽 설계</td></tr></tbody>
<tbody><tr><td align="left">3. 구현</td><td align="left">공장 씬 · 셀 배치, 주문 · 재고 · 키팅 · 컨베이어 · 검사 · 푸셔 · 팩킹 · 라벨 · 하역 · 대시보드</td></tr></tbody>
<tbody><tr><td align="left">4. 테스트</td><td align="left">통합 · MVP 한 사이클 확인, 전체 공정 시험</td></tr></tbody>
<tbody><tr><td align="left">5. 발표 준비</td><td align="left">시연 영상 녹화</td></tr></tbody>
</table>

전체 일정은 [WBS](docs/MediKit_Twin_AURIX_WBS_v1.2.xlsx)를 참고하세요.

</details>

## 14. 소스 구성

```text
Assets/_Project/
├── Scenes/        Scene_Cell.unity (셀 전체)
├── Prefabs/       로봇, 검사/라벨 스테이션, 푸셔, 하역장 등
├── Scripts/       런타임 코드 (모듈별 어셈블리 정의 MediKitTwin.*)
│   ├── Common     공통 인터페이스, CellEvents, KitData
│   ├── Recipes    키트 레시피 (RecipeSO)
│   ├── Orders     주문 읽기, 검증, 보류
│   ├── Inventory  선반 재고
│   ├── ArmA       키팅 로봇 (IK, 집기, 놓기, 베이스 접근)
│   ├── ArmB       뚜껑 덮기
│   ├── Conveyor   컨베이어와 박스 인계
│   ├── Inspection 검사 카메라, 슬롯 크롭, CNN, 규칙 판정
│   ├── Pusher     불량 배출
│   ├── Label      라벨
│   ├── Unloader   하역 AGV, 하역장
│   └── Dashboard  대시보드
├── Editor/        씬/프리팹 구성 도구, 측정 도구, 합성 데이터 도구
├── Config/        로봇 프로필, 시나리오, 선반 배치, 학습 랜덤화 설정
├── Recipes/       Recipe_EM, Recipe_BL, Recipe_DX
├── Models/        검사 CNN(ONNX)
└── Tests/         EditMode, PlayMode 시험
MLTraining/        CNN 학습 스크립트 (Assets 밖)
docs/              SRS, 인터페이스 정의서, 트러블슈팅, 도표
```

## 15. 프로젝트 기술 스택

### Simulation

<p>
  <img alt="Unity 6" src="https://img.shields.io/badge/Unity%206000.6-181717?style=for-the-badge&logo=unity&logoColor=white" />
  <img alt="URP" src="https://img.shields.io/badge/URP%2017.6-181717?style=for-the-badge&logo=unity&logoColor=white" />
  <img alt="C#" src="https://img.shields.io/badge/C%23-512BD4?style=for-the-badge&logo=dotnet&logoColor=white" />
  <img alt="Input System" src="https://img.shields.io/badge/Input%20System%201.20-555555?style=for-the-badge" />
</p>

### Robot Model

<p>
  <img alt="URDF Importer" src="https://img.shields.io/badge/URDF%20Importer%20v0.5.2-22314E?style=for-the-badge&logo=ros&logoColor=white" />
  <img alt="FAIRINO FR5" src="https://img.shields.io/badge/FAIRINO%20FR5-0085CA?style=for-the-badge" />
  <img alt="UR3" src="https://img.shields.io/badge/Universal%20Robots%20UR3-0085CA?style=for-the-badge" />
</p>

### Vision & AI

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" />
  <img alt="ONNX" src="https://img.shields.io/badge/ONNX-005CED?style=for-the-badge&logo=onnx&logoColor=white" />
  <img alt="Unity Sentis" src="https://img.shields.io/badge/Unity%20Sentis%202.6-181717?style=for-the-badge&logo=unity&logoColor=white" />
  <img alt="Synthetic Data" src="https://img.shields.io/badge/Synthetic%20Dataset-6A1B9A?style=for-the-badge" />
</p>

### Test & 협업

<p>
  <img alt="Unity Test Runner" src="https://img.shields.io/badge/Unity%20Test%20Runner-181717?style=for-the-badge&logo=unity&logoColor=white" />
  <img alt="Git" src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" />
  <img alt="GitHub" src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" />
</p>

## 16. 빠른 시작

```bash
git clone https://github.com/postwo/MediKit.git
cd MediKit
git config core.hooksPath .githooks   # 커밋 규칙 자동 검사
```

1. Unity Hub에서 이 폴더를 엽니다(에디터 6000.6.0f1). 처음 열 때 패키지를 받느라 시간이 걸립니다.
2. `Assets/_Project/Scenes/Scene_Cell.unity`를 엽니다. 공정 전체가 이 씬 하나에 있습니다.
3. Play를 누릅니다. 주문은 `Assets/StreamingAssets/Orders/orders.csv`를 읽습니다.

주문 CSV는 첫 줄이 머리글이고 열은 `순번,병원명,키트 코드,수량`입니다.

```csv
순번,병원명,키트 코드,수량
1,A병원,EM,2
2,B병원,DX,3
3,C병원,BL,4
```

시나리오(누락 확률, 설비 실패 키트, 난수 시드, 재고)는 `Assets/_Project/Config/ScenarioConfig_Default.asset`에서 바꿉니다. 폴더 구조, 에디터 도구, 시험 방법은 [docs/README.md](docs/README.md)를 참고하세요.

## 17. 문서

<table>
<thead>
<tr><th align="left">문서</th><th align="left">내용</th></tr>
</thead>
<tbody><tr><td align="left"><a href="docs/README.md">docs/README.md</a></td><td align="left">상세 안내 — 요구 환경, 폴더 구조, 에디터 도구, 시험, 협업 규칙</td></tr></tbody>
<tbody><tr><td align="left"><a href="docs/AURIX_SRS.docx">AURIX_SRS.docx</a></td><td align="left">소프트웨어 요구사항 명세서 (FR · NFR · 테스트 케이스)</td></tr></tbody>
<tbody><tr><td align="left"><a href="docs/INTERFACES.md">INTERFACES.md</a></td><td align="left">공통 인터페이스(CellEvents, KitData, RecipeSO)</td></tr></tbody>
<tbody><tr><td align="left"><a href="docs/TROUBLESHOOTING.md">TROUBLESHOOTING.md</a></td><td align="left">만난 문제와 원인 · 해결 (상세 기록은 <code>docs/troubleShooting/</code>)</td></tr></tbody>
<tbody><tr><td align="left"><a href="MLTraining/README.md">MLTraining/README.md</a></td><td align="left">CNN 학습과 성능 측정</td></tr></tbody>
<tbody><tr><td align="left"><a href="COMMIT_RULES.md">COMMIT_RULES.md</a></td><td align="left">브랜치 전략 · 커밋 메시지 · PR 규칙</td></tr></tbody>
<tbody><tr><td align="left"><a href="CONVENTION.md">CONVENTION.md</a></td><td align="left">협업, 씬, 코딩 컨벤션</td></tr></tbody>
</table>
