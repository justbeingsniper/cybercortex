# CyberCortex

Production-grade adversarial cyber simulation platform with RL-driven Red/Blue agents, Neo4j attack graph visualization, and MITRE ATT&CK mapping.

## Architecture

- **Backend**: FastAPI + PyTorch for RL inference + Neo4j integration
- **Frontend**: React + Vite + Tailwind + D3.js
- **Database**: Neo4j graph database
- **RL Training**: External training in Google Colab

## Quick Start

See USAGE_GUIDE.md for detailed step-by-step instructions.

## Features

- Adversarial simulation with trained RL agents
- Real-time event generation and tracking
- Neo4j-based attack graph visualization
- MITRE ATT&CK technique mapping
- Automated report generation
- REST API for programmatic access

## Project Structure

cybercortex/
├── backend/ # FastAPI backend + RL policies
├── frontend/ # React frontend
├── docker-compose.yml
└── README.md


## License

MIT
