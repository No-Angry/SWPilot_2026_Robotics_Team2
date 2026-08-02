# 로봇 운영체제(ROS2) 기초 및 설치·사용법 가이드

## 1. 로봇 운영체제(ROS)의 개념

**로봇 운영체제(ROS, Robot Operating System)**는 일반적인 컴퓨터 운영체제(Windows, Linux 등)처럼 캘린더나 파일 관리 시스템을 직접 제공하는 하드웨어 OS가 아닙니다.

로봇 하드웨어와 사용자 응용 프로그램 사이에서 복잡한 연산, 센서 데이터 교환, 모터 제어 등을 원활하게 연결해 주는 **메타 운영체제(Meta-Operating System)** 또는 **미들웨어(Middleware)**에 가깝습니다.

* **핵심 기능:**
  * 다양한 센서(LiDAR, 카메라 등) 및 구동기(모터)의 하드웨어 추상화
  * 프로세스 간 통신(모듈식 메시지 교환 - Topic, Service, Action)
  * 로봇 개발용 도구 및 시각화 툴(Rviz, Gazebo 등) 제공
  * 패키지 및 의존성 관리 기능 제공

---

## 2. OS 사용 여부에 따른 로봇의 차이

| 구분 | OS를 사용하는 로봇 (예: ROS 기반) | OS를 사용하지 않는 로봇 (Bare-metal) |
| :--- | :--- | :--- |
| **시스템 구조** | 고성능 SBC(라즈베리 파이, Jetson 등)나 PC에서 Linux/ROS 기반 동작 | 아두이노, STM32 등 펌웨어 레벨에서 `main()` 무한 루프로 직접 동작 |
| **적용 복잡도** | 자율주행, SLAM, AI 비전 처리 등 복잡하고 동적인 시스템 | 단순 반복 작업, 저성능 마이크로컨트롤러(MCU) 환경 |
| **모듈화 및 확장성** | 센서/알고리즘이 독립된 노드로 동작하여 모듈 추가/교체 용이 | 코드 간 결합도가 높아 기능 추가 시 전면 수정 필요 |
| **분산 처리** | 여러 컴퓨터나 보드로 연산 부담을 네트워크를 통해 분산 처리 가능 | 단일 회로 및 단일 칩 내 연산 위주 |

---

## 3. Ubuntu Linux에 ROS2 설치 방법

ROS2는 Ubuntu 버전별로 호환되는 LTS(Long Term Support) 디스트로뷰션이 지정되어 있습니다. (예: **Ubuntu 22.04 LTS** 기준 **ROS2 Humble Hawksbill**)

### Step 1. APT 패키지 저장소 설정
```bash
sudo apt update && sudo apt install curl gnupg lsb-release -y
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(source /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null
```

### Step 2. ROS2 패키지 설치 (Humble Desktop 버전 권장)
```bash
sudo apt update
sudo apt install ros-humble-desktop -y
```

### Step 3. 환경 변수 설정 (Sourcing)
```bash
source /opt/ros/humble/setup.bash
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
```

---

## 4. ROS2 패키지(Package)와 노드(Node)의 관계

ROS2의 소프트웨어 구조는 **"노드"라는 실행 단위**를 **"패키지"라는 단위로 묶어서 관리**합니다.

```text
📁 my_robot_package (패키지)
 ├── 📄 package.xml       (의존성 및 정보 설정)
 ├── 📄 CMakeLists.txt / setup.py (빌드 설정)
 └── 📂 src
      ├── ⚙️ motor_control_node (노드 1)
      ├── ⚙️ lidar_sensor_node  (노드 2)
      └── ⚙️ path_planning_node (노드 3)
```

* **노드 (Node):**
  * 로봇 시스템에서 **하나의 특정 기능(최소 단위)을 담당하는 프로세스**입니다.
  * 예: 모터 제어 노드, 카메라 이미지 수신 노드, 자율주행 경로 계획 노드 등.
  * 노드들은 메시지(Topic, Service, Action)를 통해 서로 데이터를 주고받습니다.
* **패키지 (Package):**
  * 하나 이상의 **노드, 빌드 설정 파일, 메타데이터(의존성)를 포함하는 소프트웨어 분배 단위**입니다.
  * 빌드 및 재사용성 관리를 위해 연관된 노드들과 설정 파일들을 하나의 구조로 묶어둔 상위 개념입니다.

> **관계 요약:** **`패키지 ⊃ 노드`**의 관계로, 하나의 패키지 안에는 1개 이상의 실행 가능한 노드가 포함됩니다.

---

## 5. `ros2 run` 명령어 사용법

`ros2 run`은 특정 **패키지 안에 포함된 개별 노드(실행 파일)를 실행**할 때 사용하는 가장 기본적인 명령어입니다.

### 기본 문법
```bash
ros2 run <패키지_이름> <노드_실행파일_이름>
```

### 토커(Talker) & 리스너(Listener) 데모 실행 예시

ROS2 설치 시 기본으로 제공되는 `demo_nodes_cpp` 패키지의 토커/리스너 노드로 테스트할 수 있습니다.

1. **터미널 1 - 토커(Talker) 노드 실행:**
   메시지를 주기적으로 발행(Publish)하는 노드를 실행합니다.
   ```bash
   ros2 run demo_nodes_cpp talker
   ```
   *(출력예시: `[INFO] Publishing: 'Hello World: 1'`)*

2. **터미널 2 - 리스너(Listener) 노드 실행:**
   토커가 발행한 메시지를 구독(Subscribe)하여 출력하는 노드를 실행합니다.
   ```bash
   ros2 run demo_nodes_cpp listener
   ```
   *(출력예시: `[INFO] I heard: [Hello World: 1]`)*
