#!/bin/bash
# ==============================================================================
# Interactive Demo Controller for Class Presentation (PTCL FlashFiber 2026)
# Course: Data Communication and Networking (DCN) - Fall 2026 | Habib University
# ==============================================================================

function show_menu() {
    clear
    echo "======================================================================"
    echo "   PTCL FLASHFIBER (2026) - SDN SOLUTION LIVE DEMONSTRATION MENU     "
    echo "======================================================================"
    echo " 1. [Baseline]  Verify Mininet Connectivity (pingall)"
    echo " 2. [Act 0]     Start Gaming Mice Baseline (UDP 27015 -> 10.30.0.10)"
    echo " 3. [Act 1]     Launch Compromised 1G ONT GPON Upstream Flood"
    echo " 4. [Act 2]     Launch Multi-ONT Crossfire / Carpet-Bombing LFA"
    echo " 5. [Full Eval] Run Closed-Loop Before-vs-After Simulation (XAI-SDN + CFR-RL)"
    echo " 6. [Portal]    Launch Unified NOC Web Portal (:5000)"
    echo " 7. Exit Demo"
    echo "======================================================================"
    echo -n " Select Scenario to Execute [1-7]: "
}

while true; do
    show_menu
    read choice
    case $choice in
        1)
            echo "In Mininet CLI (ptcl_flashfiber_topo.py), run: pingall"
            read -p "Press Enter to continue..."
            ;;
        2)
            echo "On h_gamer_k: python3 traffic/flashfiber_traffic.py --mode gaming --target 10.30.0.10 --duration 30"
            read -p "Press Enter to continue..."
            ;;
        3)
            echo "On h_bot_k1: python3 traffic/flashfiber_traffic.py --mode gpon_flood --target 10.30.0.10 --mbps 95 --duration 20"
            read -p "Press Enter to continue..."
            ;;
        4)
            echo "On h_bot_k2: python3 traffic/flashfiber_traffic.py --mode crossfire --target 10.30.0.30 --mbps 80 --duration 20"
            read -p "Press Enter to continue..."
            ;;
        5)
            python3 evaluation/flashfiber_simulator.py
            read -p "Press Enter to continue..."
            ;;
        6)
            python3 web/noc_dashboard.py
            ;;
        7)
            exit 0
            ;;
        *)
            echo "Invalid selection."
            sleep 1
            ;;
    esac
done
