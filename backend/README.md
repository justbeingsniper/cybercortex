# CyberCortex Backend

Production-grade FastAPI backend for adversarial cyber simulation with RL agents.

## Architecture

- **API Layer**: FastAPI REST endpoints
- **Core Pipeline**: Data loading → Environment normalization → Event simulation → Neo4j ingestion
- **RL Integration**: Red/Blue policy networks (inference-only, trained externally)
- **Graph Database**: Neo4j for event/topology storage
- **MITRE Mapping**: Static ATT&CK technique assignment

## Requirements

- Python 3.11+
- PyTorch 2.1.2
- FastAPI 0.109.0
- Neo4j 5.16.0

## Setup

1. Install dependencies:
