#!/bin/bash
# ==============================================================================
# VM 2: Mininet & Network Emulation Setup Script
# Ubuntu 20.04 / 22.04 LTS
# Course: Data Communication and Networking (DCN) - Fall 2026 | Habib University
# ==============================================================================

set -e

echo "=========================================================="
echo " Setting up VM 2: Mininet + Open vSwitch + Traffic Tools"
echo "=========================================================="

sudo apt-get update
sudo apt-get install -y mininet openvswitch-switch openvswitch-testcontroller \
    python3 python3-pip python3-setuptools net-tools iproute2 \
    iperf iperf3 hping3 tcpdump curl wget git

sudo systemctl enable openvswitch-switch
sudo systemctl start openvswitch-switch

# Verify Open vSwitch is working
sudo ovs-vsctl show

echo "=========================================================="
echo " VM 2 SETUP COMPLETE!"
echo "=========================================================="
echo "To run the PTCL FlashFiber (2026) Network Emulation:"
echo "sudo python3 topology/ptcl_flashfiber_topo.py --controller-ip <VM1_IP> --controller-port 6653 --sflow-ip <VM1_IP>"
echo ""
echo "Example:"
echo "If VM 1 has IP 192.168.100.10, run:"
echo "sudo python3 topology/ptcl_flashfiber_topo.py --controller-ip 192.168.100.10 --controller-port 6653 --sflow-ip 192.168.100.10"
echo "=========================================================="
