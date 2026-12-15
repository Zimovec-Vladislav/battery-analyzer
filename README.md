# Drone Battery Analyzer

A Python-based telemetry analysis tool for monitoring drone battery health and triggering automated failsafe actions.

## 📋 Overview

This project provides a robust battery monitoring system for unmanned aerial vehicles (UAVs). It analyzes voltage readings from drone batteries in real-time, detects critical conditions, and determines when to trigger Return-To-Launch (RTL) failsafe protocols.

The system is designed to prevent false positives by requiring consecutive critical readings before triggering failsafe actions, ensuring safe operation during temporary voltage drops caused by high-throttle maneuvers.

## 🎯 Problem Statement

Drone batteries can experience sudden voltage drops during aggressive maneuvers or due to aging cells. Without proper monitoring, this can lead to:
- Unexpected power loss mid-flight
- Crashed drones and damaged equipment
- Safety hazards in populated areas

This tool provides a software layer that analyzes battery telemetry and makes intelligent decisions about when to initiate emergency procedures.

## ✨ Features

- **Real-time voltage analysis**: Monitor battery voltage across multiple cells
- **Three-tier status system**: Normal, Warning, and Critical states
- **Intelligent RTL triggering**: Requires consecutive critical readings to prevent false positives
- **Configurable thresholds**: Customize voltage limits based on battery chemistry
- **Comprehensive test coverage**: 10+ unit tests ensuring reliability
- **Production-ready code**: Clean architecture with modular design

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/drone-battery-analyzer.git
cd drone-battery-analyzer
