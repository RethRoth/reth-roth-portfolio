from sqlalchemy.orm import Session
from app.core.security import hash_password
from app.models.workspace import (
    User, PortfolioProfile, PortfolioSkill, PortfolioExperience, PortfolioProject
)

def seed_initial_data(db: Session) -> None:
    if not db.query(User).filter(User.email == "rethroth21@gmail.com").first():
        db.add(User(
            email="rethroth21@gmail.com",
            password_hash=hash_password("RethRoth@2026"),
            full_name="Reth Roth",
            role="admin",
            is_active=True,
        ))

    if not db.query(PortfolioProfile).first():
        db.add(PortfolioProfile(
            full_name="Reth Roth",
            headline="IT Cybersecurity Technician | Network Security Enthusiast | Cisco Networking | SDA | Routing & Switching | VPN | Network Security",
            bio=(
                "IT professional with experience in IT support, enterprise network access administration, "
                "and cybersecurity fundamentals. Working in an airport IT environment with exposure to "
                "Cisco DNA Center / Catalyst Center Software-Defined Access (SDA), port assignment, "
                "connectivity troubleshooting, log monitoring, backup verification, and airport operational "
                "systems (DCS, CAN, FIDS, and Interface Services). Career Goal: Network Security Engineer / "
                "Cybersecurity Engineer."
            ),
            location="Phnom Penh, Cambodia",
            email="rethroth21@gmail.com",
            phone="+855 10 335 724",
            linkedin_url="https://www.linkedin.com/in/reth-roth-it",
            youtube_url="https://www.youtube.com/@rethroth",
        ))

    if db.query(PortfolioSkill).count() == 0:
        for cat, name, prof, order in [
            ("Top Skills", "DHCP, DNS & Customer Service", 92, 1),
            ("Network Security & SDA", "Cisco DNA Center / Catalyst Center SDA", 90, 2),
            ("Routing & Switching", "VLAN, OSPF, BGP, EIGRP, ACL & Segmentation", 88, 3),
            ("Cybersecurity & VPN", "IPsec VPN & Palo Alto Networks Cybersecurity", 86, 4),
            ("IT Support & Ops", "Windows Server, Active Directory, DCS / CAN / FIDS", 92, 5),
        ]:
            db.add(PortfolioSkill(category=cat, name=name, proficiency=prof, sort_order=order))

    if db.query(PortfolioExperience).count() == 0:
        db.add_all([
            PortfolioExperience(
                item_type="work",
                organization="Cambodia Airports (Techo International Airports)",
                title="IT Cybersecurity Technician",
                period="Oct 2025 - Present",
                description="Enterprise network connectivity, Cisco DNA/Catalyst Center SDA, log monitoring, backup verification, and airport operational systems (DCS, CAN, FIDS, Interface Services).",
            ),
            PortfolioExperience(
                item_type="work",
                organization="Cambodia Airways",
                title="IT Service Engineer",
                period="Jan 2023 - Oct 2025",
                description="Hardware/software installation, multi-office network support, WFH/APM/OA and email administration, helpdesk, data center preventive checks, and inventory.",
            ),
            PortfolioExperience(
                item_type="work",
                organization="CC Computer",
                title="IT Technical Support & Computer Seller",
                period="Nov 2018 - Jan 2023",
                description="Windows/macOS and PC hardware installation, LAN maintenance, security/privacy, troubleshooting, repair logs, inventory, and user training.",
            ),
            PortfolioExperience(
                item_type="education",
                organization="Build Bright University",
                title="B.Sc. in Science and Technology, Information Technology",
                period="Nov 2019 - Feb 2023",
                description="GPA 3.19. Skills: Windows Server, Communication (+16 skills).",
            ),
            PortfolioExperience(
                item_type="education",
                organization="Hun Sen Por Rieng High School",
                title="High School Diploma, General Class",
                period="Oct 2015 - Aug 2018",
                description="Secondary education in Cambodia.",
            ),
            PortfolioExperience(
                item_type="certification",
                organization="Certifications",
                title="Palo Alto Networks Cybersecurity, IPsec VPN Deployment, Intro to Pen Testing, Network Addressing & ISO/QMS Awareness",
                period="Certified",
                description="Cybersecurity, enterprise VPNs, network troubleshooting, pen testing basics, and QMS awareness.",
            ),
        ])

    if db.query(PortfolioProject).count() == 0:
        db.add_all([
            PortfolioProject(
                title="Enterprise Campus SDA & Airport Operational Systems",
                summary="Port provisioning, access control, log monitoring, backup verification, and support for DCS, CAN, FIDS, and Interface Services.",
                tech_stack=["Cisco SDA", "Catalyst Center", "DCS / CAN / FIDS"],
                demo_url="",
            ),
            PortfolioProject(
                title="Routing, Switching & IPsec VPN Lab Architecture",
                summary="Multi-area OSPF, BGP, EIGRP, VLAN segmentation, ACLs, and site-to-site IPsec VPN topologies.",
                tech_stack=["Cisco IOS", "OSPF / BGP / EIGRP", "IPsec VPN"],
                demo_url="",
            ),
        ])

    db.commit()
