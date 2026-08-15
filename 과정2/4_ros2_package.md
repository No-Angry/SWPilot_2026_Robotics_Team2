# ROS2 패키지 및 파이썬 빌드 시스템 조사 보고서

## 1. ROS2 colcon 빌드 도구
`colcon`(collective construction)은 ROS2에서 사용하는 통합 빌드 도구입니다.

- **역할**: 워크스페이스 내의 여러 패키지를 자동으로 탐색하고, 의존성 그래프에 따라 올바른 순서로 빌드 및 설치를 수행합니다. C++(`ament_cmake`), Python(`ament_python`) 등 다양한 빌드 시스템을 단일 명령어로 일괄 처리합니다.
- **주요 생성 디렉토리**:
  - `build/`: 빌드 과정에서 생성되는 중간 파일 및 캐시가 저장되는 공간입니다.
  - `install/`: 실행 파일, 라이브러리, 환경 설정 스크립트(`setup.bash` 등)가 설치되는 공간입니다.
  - `log/`: 각 패키지 빌드 과정의 로그 및 에러 메시지가 기록되는 공간입니다.

---

## 2. Python 기반 ROS2 빌드 시스템 및 ros2 pkg create
- **ament_python 빌드 시스템**:
  - ROS2에서 순수 Python 노드 및 모듈을 패키징할 때 사용하는 표준 빌드 타입입니다.
  - 내부적으로 표준 Python 패키징 도구인 `setuptools`를 기반으로 작동하며, `setup.py`에 정의된 엔트리 포인트를 통해 실행 가능한 ROS2 노드 바이너리를 등록합니다.
- **ros2 pkg create 사용법**:
  - 기본 문법: `ros2 pkg create <패키지_이름> --build-type <빌드_타입> --dependencies <의존성_패키지_목록>`
  - 본 실습 적용 명령:
    ```bash
    ros2 pkg create my_robot_controller --build-type ament_python --dependencies rclpy
    ```

---

## 3. rclpy 패키지 개요
- **정의**: ROS Client Library for Python의 약자로, Python 언어로 ROS2 노드를 구현할 수 있도록 지원하는 핵심 클라이언트 라이브러리입니다.
- **주요 용도**:
  - ROS2 통신 요소인 Node, Topic(Publisher/Subscriber), Service(Client/Server), Action 등의 생성 및 제어
  - 콜백 실행 및 이벤트 처리를 관리하는 Executor와 Timer 기능 제공
  - ROS2 파라미터(Parameter) 선언, 조회, 변경 기능 제공

---

## 4. 워크스페이스 및 패키지 디렉토리 구조 (tree 실행 결과)

```text
/home/user/ros2_ws
├── build
│   ├── COLCON_IGNORE
│   └── my_robot_controller
├── install
│   ├── COLCON_IGNORE
│   ├── _local_setup_util_ps1.py
│   ├── _local_setup_util_sh.py
│   ├── local_setup.bash
│   ├── local_setup.ps1
│   ├── local_setup.sh
│   ├── local_setup.zsh
│   ├── my_robot_controller
│   ├── setup.bash
│   ├── setup.ps1
│   ├── setup.sh
│   └── setup.zsh
├── log
│   ├── COLCON_IGNORE
│   ├── build_2026-08-15_20-38-00
│   ├── latest
│   └── latest_build -> latest
└── src
    └── my_robot_controller
        ├── my_robot_controller
        │   └── __init__.py
        ├── package.xml
        ├── resource
        │   └── my_robot_controller
        ├── setup.cfg
        ├── setup.py
        └── test
            ├── test_copyright.py
            ├── test_flake8.py
            └── test_pep257.py
```

---

## 5. package.xml과 setup.py의 역할 및 구조

### 1) package.xml
- **역할**: 패키지의 메타데이터(이름, 버전, 라이선스, 작성자 정보)와 빌드/실행에 필요한 의존성(dependencies)을 정의하는 파일입니다.
- **핵심 구조**:
  - `<name>`, `<version>`, `<description>`, `<maintainer>`, `<license>`: 패키지 식별 및 라이선스 정보
  - `<buildtool_depend>`: 패키지 빌드에 필요한 도구 정의 (`ament_python`)
  - `<depend>` 또는 `<exec_depend>`: 실행 시 필요한 라이브러리 정의 (`rclpy`)
  - `<export>`: 빌드 시스템 유형을 선언 (`<build_type>ament_python</build_type>`)

### 2) setup.py
- **역할**: Python 표준 패키징 스크립트로, 모듈 설치 경로, 리소스 파일 복사 규칙, CLI에서 실행할 노드 실행 파일(Entry Points)을 정의합니다.
- **핵심 구조**:
  - `packages`: 빌드에 포함할 파이썬 서브 패키지 디렉토리 목록
  - `data_files`: `package.xml` 및 리소스 마커 파일을 `install/` 디렉토리로 복사하는 규칙
  - `entry_points`: 터미널에서 `ros2 run <패키지명> <실행파일>` 형태로 호출할 노드 스크립트와 메인 함수를 매핑 (`console_scripts`)
