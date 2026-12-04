CPU_SPEC=$(lscpu | grep "Model name" | sed 's/Model name:[ \t]*//')
CPU_CORES=$(lscpu | grep "^CPU(s):" | awk '{print $2}')
RAM_SPEC=$(free -h | awk '/^Mem:/ {print $2 " total / " $7 " available"}')
DISK_SPEC=$(lsblk -d -o NAME,SIZE,ROTA,TYPE | awk 'NR==2 {print $2 " " ($3=="0"?"SSD":"HDD")}')
OS_SPEC=$(uname -srmo)

cat << EOF > Linux/system_profile.md
# Workstation System Profile

**Student:** Naman Kumar | **Email:** wp06082025907n@gmail.com  
**GitHub:** https://github.com/Namankumar21 | **LinkedIn:** https://www.linkedin.com/in/naman-kumar-77809a454/

| Component | Specification |
| :--- | :--- |
| CPU Model Name & Cores | ${CPU_SPEC} (${CPU_CORES} cores) |
| Total RAM & Available RAM | ${RAM_SPEC} |
| Primary Storage Size & Type | ${DISK_SPEC} |
| Operating System & Kernel Version | ${OS_SPEC} |

## Binary Number Representation

### 1. Decimal 75 to Binary (Repeated Division by 2)
- 75 ÷ 2 = 37 remainder **1**
- 37 ÷ 2 = 18 remainder **1**
- 18 ÷ 2 = 9 remainder **0**
- 9 ÷ 2 = 4 remainder **1**
- 4 ÷ 2 = 2 remainder **0**
- 2 ÷ 2 = 1 remainder **0**
- 1 ÷ 2 = 0 remainder **1**
- **8-Bit Binary of 75:** \`01001011\`
- **Hexadecimal of 75:** \`0x4B\`

### 2. Two's Complement Representation of -75 (8-Bit)
- **+75 in 8-Bit Binary:** \`01001011\`
- **One's Complement (Invert Bits):** \`10110100\`
- **Two's Complement (Add 1):** \`10110101\`

## Essential Linux Commands Summary

| Command | Description |
| :--- | :--- |
| \`lscpu\` | Displays CPU architecture information |
| \`free -h\` | Displays total, used, and available RAM in human-readable format |
| \`lsblk\` | Lists block storage devices and rotational status |
| \`uname -a\` | Prints kernel name, version, and machine architecture |
| \`ps aux --sort=-%mem \| head -10\` | Lists top memory-consuming processes |
| \`df -h\` | Displays disk space usage of mounted filesystems |
EOF
