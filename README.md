# STMS (Station Tank Monitoring System)

STMS เป็นระบบสำหรับ **Monitoring และจัดการข้อมูลถังน้ำมันเชื้อเพลิง**  
โดยใช้ Raspberry Pi เป็นตัวประมวลผลหลัก และใช้ Node-RED, InfluxDB, Grafana สำหรับจัดการและแสดงผลข้อมูล พร้อมทั้งแสดงผลผ่าน **Samkoon HMI**

---

## System Overview

ระบบประกอบด้วยส่วนหลักดังนี้

- **Raspberry Pi** → รันระบบ backend ผ่าน Docker
- **Node-RED** → จัดการ Flow และ Data Processing
- **InfluxDB** → เก็บข้อมูล Sensor
- **Grafana** → Dashboard สำหรับดูข้อมูล
- **Mosquitto (MQTT)** → รับส่งข้อมูล
- **Samkoon HMI** → แสดงผลและควบคุมระบบ

---

## Project Structure

โปรเจคนี้แบ่งออกเป็น 2 ส่วนหลัก

```
STMS
│
├── IOTstackBackup
│   └── โค้ดทั้งหมดสำหรับการทำงานของระบบผ่าน Docker
│
└── SKToolData
    └── ไฟล์หน้าจอ Samkoon (.skr / .skm)
```

### 1. IOTstackBackup

ใช้สำหรับเก็บ

- Docker configuration
- Node-RED flows
- InfluxDB configuration
- Grafana dashboards
- MQTT (Mosquitto)

ส่วนนี้จะใช้รันบน **Raspberry Pi**

---

### 2. SKToolData

ใช้เก็บไฟล์หน้าจอของ **Samkoon HMI**

ไฟล์ที่ใช้

```
.skr
.skm
```

หากต้องการเปิดหรือแก้ไขต้องใช้โปรแกรม

```
SKTool 7.1
```

ขั้นตอนการเปิด

1. เปิดโปรแกรม SKTool 7.1
2. Import ไฟล์ `.skr` หรือ `.skm`
3. จะเห็นหน้าจอ HMI ที่ออกแบบไว้
4. สามารถแก้ไขและ Download ลงจอ Samkoon ได้

---

## System Requirements

ระบบต้องใช้ **Fixed IP จำนวน 2 IP**

| Device | Description |
|------|------|
| Raspberry Pi | สำหรับรันระบบ backend |
| Samkoon HMI | สำหรับแสดงผลหน้าจอและควบคุมระบบ |

---

## Installation & Setup

### Raspberry Pi Setup

นำโฟลเดอร์

```
IOTstackBackup
```

ไปไว้ใน Raspberry Pi และรันระบบผ่าน Docker

ระบบจะประกอบด้วย

- Node-RED
- InfluxDB
- Grafana
- Mosquitto
- Portainer

---

### Samkoon HMI Setup

1. เปิดไฟล์ `.skr` หรือ `.skm` ด้วย **SKTool 7.1**
2. แก้ไขหน้าจอให้เรียบร้อย
3. Download ลงจอ Samkoon
4. Restart หน้าจอ

จากนั้นตั้งค่า

- IP Address
- การเชื่อมต่อ Node-RED
- InfluxDB

---

## Node-RED Configuration

ใน Node-RED ต้องตั้งค่า address ของ InfluxDB ใน node ต่อไปนี้

```
realtime_data
fuel_load_data
leak_test_data
```

ตัวอย่าง address

```
[v1.x] influxdb:8086/asg_sensor_data
```

ให้ตั้งค่าในช่อง **Server**

---

## MQTT Subscription

ใน Node-RED ให้ subscribe topic ตามชื่อ service ที่ตั้งไว้ในโปรแกรม **SKTool**

---

## Grafana Setup

1. เปิด Grafana
2. ไปที่เมนู **Connections**
3. หากยังไม่มี Data Source ให้เลือก **Add new connection**
4. เลือก **InfluxDB**
5. ตั้งค่า URL เช่น

```
http://influxdb:8086
```

---

## Access Information

### Raspberry Pi

| Item | Value |
|-----|------|
| User | asgpi4 |
| Password | 12345678 |

---

## System Ports

| Service | Port |
|------|------|
| Grafana | 3000 |
| Node-RED | 1880 |
| Portainer | 9000 |
| Mosquitto | 1883 |
| InfluxDB | 8086 |

ตัวอย่างการเข้าถึง

```
http://<PI_IP>:3000
```

---

## Service Login Information

### Grafana

Admin

```
User : admin
Pass : admin12345678
```

User

```
User : user1
Pass : 12345678
```

---

### Portainer

```
User : admin
Pass : admin12345678
```

---

## Notes

- ต้องตั้งค่า **IP Address ของ Raspberry Pi และ HMI ให้ถูกต้อง**
- Node-RED ต้องตั้งค่า InfluxDB ให้ตรงกับระบบ
- HMI ต้องตั้งค่า MQTT / Node-RED ให้ตรงกับ service name

---

## Technologies Used

- Docker
- Node-RED
- InfluxDB
- Grafana
- Mosquitto MQTT
- Raspberry Pi
- Samkoon HMI
- SKTool 7.1