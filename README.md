# 🖥️ Operating Systems Core Subsystems Simulation

A comprehensive simulation suite focusing on low-level core Operating System concepts: **Free Space Management (Bitmap Technique)** and **Disk Scheduling Algorithms (FCFS, SSTF, SCAN)**. Developed as a practical lab implementation, this project bridges theoretical memory/storage management models with modular Python implementations.

[![GitHub license](https://img.shields.io/github/license/Dusyaant/Coding-challenge-OS?style=flat-square&color=blue)](https://github.com/Dusyaant/Coding-challenge-OS)
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue?style=flat-square&logo=python)](https://www.python.org/)
[![Academic Project](https://img.shields.io/badge/Academic-OS%20Lab-orange?style=flat-square)](#author)

---

## 🎯 Introduction & Objectives

In modern Operating Systems, efficient data storage depends entirely on two crucial subsystems: how the OS tracks unallocated blocks on a storage drive and how the physical disk arm travels to read/write data blocks. 

The primary objectives of this project are:
* To implement a space-efficient tracking tool modeling physical disk sector allocation via **Bitmask grids**.
* To simulate mechanical disk head behaviors under varying scheduling strategies (**FCFS, SSTF, SCAN**) and calculate their overall performance efficiency (Total Seek Time).
* To mathematically demonstrate how algorithm selection impacts disk I/O performance bottleneck reduction.

---

## ⚙️ Concepts Covered (Operating Systems)

This simulator implements two central modules of Storage and File System Management:
1. **Free Space Management:** Emulating a low-level volume table using a space-optimized array where bits directly represent physical drive block Availability.
2. **Disk Arm Optimization Architecture:** Simulating scheduling policies designed to reduce the mechanical wear, latency, and travel distance of secondary storage read/write components.

---

## ✨ Features

### 📍 Module 1: Bitmap Free Space Manager (`Question 2.py`)
* **State Mapping:** Represents free blocks as `0` and allocated blocks as `1`.
* **Dynamic Allocation Execution:** Automatically searches, isolates, and provisions available blocks based on user demands.
* **Granular Deallocation:** Resets designated blocks from `1` back to `0`, making them immediately available for future requests.
* **Boundary Validation:** Gracefully handles errors such as space exhaustion and out-of-bounds address configurations.

### 💿 Module 2: Algorithmic Disk Head Scheduler (`Question 3.py`)
* **FCFS (First-Come, First-Served):** Processes I/O tracks strictly in their arrival order.
* **SSTF (Shortest Seek Time First):** Dynamically calculates and targets the closest track segment to the current head location to reduce latency.
* **SCAN (Elevator Algorithm):** Sweeps the disk surface linearly toward boundary `0`, handles outstanding tracks in its path, and changes direction to clear remaining sectors.
* **Comparative Analytics:** Evaluates all three models simultaneously to determine the best-performing algorithm based on minimal head movement.

---

## 🛠️ Technologies Used

* **Language:** Python 3.8+ 
* **Standard Core Libraries:** `sys`, `os` (No external heavyweight dependencies required, ensuring maximum cross-platform compatibility).
* **Data Structures:** Multi-dimensional arrays, vector lists, and hash mapping objects.

---

## 🔄 Project Workflow & Execution Logic

The application models system workloads using a strict **Input ➔ Processing ➔ Output** pipeline architecture:

```text
  [ USER INPUT ] ➔ Raw Disk Bitmaps, Track Sequences & Head Anchors
         │
         ▼
[ PROCESSING LAYER ]
   ├── Module 1: Parses bit array lists and alters states (0 ⮀ 1)
   └── Module 2: Calculates mathematical differences: |Current - Target|
         │
         ▼
  [ OUTPUT GRID ] ➔ Prints final Bitmaps, Seek Sequences, and Performance Metrics

