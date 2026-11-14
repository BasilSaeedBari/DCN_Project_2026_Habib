#!/bin/bash
# ==============================================================================
# Interactive Demo Controller for Class Presentation
# Course: Data Communication and Networking (DCN) - Fall 2026 | Habib University
# ==============================================================================

function show_menu() {
    clear
    echo "======================================================================"
    echo "   PTCL 2010 PIE NETWORK - SDN SOLUTION LIVE DEMONSTRATION MENU     "
    echo "======================================================================"
    echo " 1. [Baseline]  Check Network Connectivity (Pingall & Initial Latency)"
    echo " 2. [Act 1]     Start CS 1.6 Game Server & Gamer Session (25ms baseline)"
    echo " 3. [Act 2A]    Launch Direct Rage DoS Attack (UDP 27015 Flood)"
    echo " 4. [Act 2B]    Apply SDN Micro-Quarantine (Isolate flood at Ingress PE)"
    echo " 5. [Act 3]     Targeted Subscriber DoS & Ingress Shield Mitigation"
    echo " 6. [Act 4A]    Launch INDIRECT DDoS (Crossfire / Link Flooding Attack)"
    echo " 7. [Act 4B]    Apply SDN Dynamic Rerouting (Elephant Flow Steering)"
    echo " 8. [Act 5]     Multi-Table Packet Inspection (Block Oversized ICMP)"
    echo " 9. Exit Demo"
    echo "======================================================================"
    echo -n " Select Scenario to Execute [1-9]: "
}

while true; do
    show_menu
    read choice
    case $choice in
        1)
            echo "Running connectivity check inside Mininet..."
            echo "In Mininet CLI, run: pingall"
            read -p "Press Enter to continue..."
            ;;
        2)
            echo "Starting Game Server on h_game and Game Client on h_gamer1..."
            echo "Command for h_game: python3 traffic/traffic_generator.py --mode game-server &"
            echo "Command for h_gamer1: python3 traffic/traffic_generator.py --mode game-client --duration 60"
            read -p "Press Enter to continue..."
            ;;
        3)
            echo "Attacker h_rage launching UDP 27015 flood against Game Server..."
            echo "Command for h_rage: python3 traffic/traffic_generator.py --mode rage-dos --target-ip 10.3.0.10 --duration 45"
            read -p "Press Enter to continue..."
            ;;
        4)
            echo "Pushing SDN Micro-Quarantine Rule to OpenDaylight / OVS..."
            python3 controller/ptcl_sdn_orchestrator.py --trigger-rage-defense
            read -p "Press Enter to continue..."
            ;;
        5)
            echo "Simulating Targeted Subscriber ADSL crash and SDN Ingress Shield..."
            python3 controller/ptcl_sdn_orchestrator.py --trigger-victim-shield
            read -p "Press Enter to continue..."
            ;;
        6)
            echo "Launching INDIRECT CROSSFIRE DDoS (Saturating s1 <-> s5 transit link)..."
            echo "Command on h_rage / h_bot1: python3 traffic/traffic_generator.py --mode crossfire-attack --duration 45"
            read -p "Press Enter to continue..."
            ;;
        7)
            echo "Applying SDN Dynamic Rerouting (Steering bulk traffic to s2 Lahore core)..."
            python3 controller/ptcl_sdn_orchestrator.py --trigger-crossfire-defense
            read -p "Press Enter to continue..."
            ;;
        8)
            echo "Testing Multi-Table Ingress Hygiene (Dropping oversized ICMP / Ping of Death)..."
            echo "Command on h_gamer1: ping -c 5 -s 1500 10.3.0.10 (Should be DROPPED by Table 0)"
            read -p "Press Enter to continue..."
            ;;
        9)
            echo "Exiting demo."
            exit 0
            ;;
        *)
            echo "Invalid selection."
            sleep 1
            ;;
    esac
done
