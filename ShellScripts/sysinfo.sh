cat << 'EOF' > ShellScripts/sysinfo.sh
#!/bin/bash
# CSE103 Capstone Q2 — System Information & Student Identity Script

echo "=================================================="
echo "         DEVELOPER WORKSTATION REPORT             "
echo "=================================================="
echo "Student Name : Naman Kumar"
echo "Roll Number  : [YOUR_ROLL_NUMBER]"
echo "University   : K.R. Mangalam University, Gurugram"
echo "Email        : wp06082025907n@gmail.com"
echo "GitHub       : https://github.com/Namankumar21"
echo "LinkedIn     : https://www.linkedin.com/in/naman-kumar-77809a454/"
echo "Date & Time  : $(date)"
echo "--------------------------------------------------"
echo "User & Host  : $(whoami)@$(hostname)"
echo "OS & Kernel  : $(uname -sr)"
echo "Uptime       : $(uptime -p)"
echo "--------------------------------------------------"
echo "Memory Usage :"
free -h
echo "--------------------------------------------------"
echo "Disk Usage   :"
df -h /
echo "=================================================="
EOF

