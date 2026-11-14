#!/bin/bash
# ==============================================================================
# VM 1: SDN Controller & Telemetry Hub Setup Script
# Ubuntu 20.04 / 22.04 LTS
# Course: Data Communication and Networking (DCN) - Fall 2026 | Habib University
# ==============================================================================

set -e

echo "=========================================================="
echo " Setting up VM 1: OpenDaylight + sFlow-RT + Python Hub"
echo "=========================================================="

sudo apt-get update
sudo apt-get install -y openjdk-11-jre-headless wget curl git python3 python3-pip net-tools

# Install Python requirements
pip3 install requests

# -------------------------------------------------------------
# 1. Download & Install sFlow-RT
# -------------------------------------------------------------
echo "[1/3] Installing sFlow-RT..."
cd ~
if [ ! -d "sflow-rt" ]; then
    wget https://inmon.com/products/sFlow-RT/sflow-rt.tar.gz
    tar -xvzf sflow-rt.tar.gz
    rm sflow-rt.tar.gz
fi

# Install Mininet dashboard and flow browsing apps for sFlow-RT
cd ~/sflow-rt
./get-app.sh sflow-rt mininet-dashboard || true
./get-app.sh sflow-rt browse-flows || true
./get-app.sh sflow-rt ddos-protect || true

echo "sFlow-RT installed successfully!"

# -------------------------------------------------------------
# 2. Download & Install OpenDaylight (ODL)
# -------------------------------------------------------------
echo "[2/3] Setting up OpenDaylight (Sodium / Magnesium / Silicon)..."
cd ~
if [ ! -d "opendaylight" ]; then
    mkdir -p opendaylight
    cd opendaylight
    # Download ODL distribution (Standard OpenFlow 1.3 controller package)
    echo "Downloading OpenDaylight package (this may take a few minutes)..."
    wget -q --show-progress https://nexus.opendaylight.org/content/repositories/opendaylight.release/org/opendaylight/integration/karaf/0.12.3/karaf-0.12.3.tar.gz -O odl.tar.gz || \
    wget -q --show-progress https://nexus.opendaylight.org/content/repositories/opendaylight.release/org/opendaylight/integration/opendaylight/0.14.3/opendaylight-0.14.3.tar.gz -O odl.tar.gz
    tar -xzf odl.tar.gz --strip-components=1
    rm odl.tar.gz
fi

echo "OpenDaylight downloaded!"

# -------------------------------------------------------------
# 3. Startup Verification Instructions
# -------------------------------------------------------------
echo "=========================================================="
echo " VM 1 SETUP COMPLETE!"
echo "=========================================================="
echo "To start the environment on VM 1:"
echo "1. Start OpenDaylight:"
echo "   cd ~/opendaylight/bin && ./karaf"
echo "   (Inside Karaf console, run):"
echo "   feature:install odl-restconf odl-l2switch-switch odl-openflowplugin-flow-services-rest"
echo ""
echo "2. Start sFlow-RT in another terminal:"
echo "   cd ~/sflow-rt && ./start.sh"
echo "   Access Web UI: http://<VM1_IP>:8008"
echo ""
echo "3. Run the PTCL SDN Orchestrator:"
echo "   python3 controller/ptcl_sdn_orchestrator.py --odl-ip 127.0.0.1 --sflow-ip 127.0.0.1"
echo "=========================================================="
