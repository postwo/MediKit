#!/usr/bin/env python3
"""README 시퀀스 다이어그램을 다시 만든다:  python3 docs/diagrams/sequences.py  (google-chrome 필요)"""
from pathlib import Path

from seqkit import me, msg, note, sequence

OUT = Path(__file__).resolve().parent.parent / 'images' / 'sequence'
ARM_A = ('로봇암 A', 'FR5 · 이동 베이스', 'blue', 'bot')
CONV = ('컨베이어', 'Conveyor', 'orange', 'conveyor')
VISION = ('비전 검사', '슬롯 크롭 CNN', 'pink', 'scan')
DASH = ('대시보드', 'uGUI', 'gray', 'grid')

sequence(OUT / 'scenario1_normal_kit.png', 'Scenario 1. 정상 키트 처리 (주문 → 출하)',
         '설비끼리 직접 참조하지 않고 CellEvents 신호로만 주고받는다 (로봇암 A만 주문 관리에서 다음 키트를 가져감)',
         [('운영자', 'Play · 주문 적용', 'purple', 'user'), ('주문 관리', 'Orders · Recipes', 'green', 'csv'), ARM_A, CONV, VISION,
          ('로봇암 B', 'UR3 · 뚜껑', 'blue', 'bot'), ('라벨', 'Label', 'orange', 'tag'), ('하역 AGV', 'Unloader', 'blue', 'forklift'), DASH], [
             msg(0, 1, '주문 CSV 적용 (orders.csv)'),
             me(1, '주문을 키트 단위로 풀고 레시피(EM · BL · DX) 적용'),
             msg(2, 1, 'TryGetNext() — 다음 키트 요청'),
             msg(1, 2, 'KitData · 레시피 반환', True),
             me(2, '재고에서 꺼내(TryTake) 박스 슬롯에 배치'),
             msg(2, 3, 'KitReady', hot=True),
             msg(3, 4, 'AtInspection', hot=True),
             me(4, '슬롯 크롭 → CNN 분류 → KitData.Verdict = 정상'),
             msg(4, 3, 'InspectionResult', True),
             msg(4, 8, 'InspectionResult (판정 · 방식 표시)', True),
             msg(3, 5, 'AtPacking', hot=True),
             me(5, '박스 크기(L · M)에 맞는 뚜껑을 집어 덮음'),
             msg(5, 3, 'LidClosed', True),
             msg(5, 6, 'LidClosed', hot=True),
             me(6, '병원명 · 로트번호 라벨 표시'),
             msg(3, 7, 'AtConveyorEnd', hot=True),
             me(7, '하역장 키트별 구역(EM · BL · DX)에 내려놓기'),
             msg(7, 8, 'KitShipped', hot=True),
             me(8, '시간당 출하량 · 리드타임 · 누락률 갱신'),
         ], 210)

sequence(OUT / 'scenario2_reject.png', 'Scenario 2. 불량 키트 배출',
         '누락 규칙으로 빠진 구성품을 검사가 잡아내고, 푸셔가 불량 박스로 분리한다',
         [ARM_A, CONV, VISION, ('푸셔', 'Pusher', 'orange', 'pusher'), ('불량 박스', 'RejectBin', 'gray', 'trash'), DASH], [
             me(0, '설정 규칙에 따라 구성품 1개를 집지 않음 (FR-04)'),
             msg(0, 1, 'KitReady', hot=True),
             msg(1, 2, 'AtInspection', hot=True),
             me(2, '레시피와 불일치 슬롯 발견 → IsPass = false'),
             msg(2, 3, 'InspectionResult (불량 · MissingSlots)', hot=True),
             msg(2, 5, 'InspectionResult', True),
             msg(3, 4, '박스를 밀어 불량 박스에 넣음'),
             msg(3, 1, 'KitRejected', hot=True),
             me(1, '검사 구역이 비었음 → 다음 박스 투입'),
             msg(3, 5, 'KitRejected · 불량 누적 표시', True),
             note(3, 4, '정원이 차면 불량 박스를 비움'),
             msg(4, 5, 'RejectBinCleared', True),
         ], 260)

sequence(OUT / 'scenario3_stock_hold.png', 'Scenario 3. 재고 소진과 주문 보류 · 재개',
         '재고가 0이면 그 주문만 보류하고 다음 주문을 처리, 보충되면 보류 주문을 맨 앞에서 재개',
         [ARM_A, ('재고', '자재 선반 12칸', 'gray', 'warehouse'), ('주문 관리', 'Orders', 'green', 'csv'), DASH], [
             msg(0, 1, 'TryTake(선반 칸, 주문 순번)'),
             msg(1, 0, 'false (재고 0)', True),
             msg(1, 2, 'StockEmpty (선반 칸 ID, 주문 순번)', hot=True),
             msg(1, 3, 'StockEmpty', True),
             me(2, '해당 주문 보류'),
             msg(2, 3, 'OrderHeld', True),
             me(0, '키팅 중단 — 담았던 구성품은 재고로 되돌리고 박스 제거'),
             msg(0, 2, 'TryGetNext() — 다음 키트 요청'),
             msg(2, 0, '다음 주문의 키트 반환', True),
             me(1, '30초(시뮬레이션 시간) 뒤 자동 보충'),
             msg(1, 2, 'StockRefilled', hot=True),
             msg(1, 3, 'StockRefilled', True),
             me(2, '보류 주문을 대기열 맨 앞으로'),
             msg(2, 3, 'OrderResumed', True),
             note(2, 3, '같은 주문이 3번 보류되면 WarningRaised'),
         ], 360)
