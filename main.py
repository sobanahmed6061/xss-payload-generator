#!/usr/bin/env python3
"""
XSS Payload Generator - Educational Framework
Author: Soban Ahmed
Organization: ITSOLERA (PVT) LTD
Purpose: Educational payload generation for authorized testing only

⚠️ ETHICAL USE ONLY - For learning and authorized penetration testing
"""

import argparse
import sys

def print_banner():
    """Display tool banner"""
    banner = """
   ═══════════════════════════════════════════════════════════════
    
           ██╗  ██╗███████╗███████╗
           ╚██╗██╔╝██╔════╝██╔════╝
            ╚███╔╝ ███████╗███████╗
            ██╔██╗ ╚════██║╚════██║
           ██╔╝ ██╗███████║███████║
           ╚═╝  ╚═╝╚══════╝╚══════╝
           
           PAYLOAD GENERATOR
           
    ═══════════════════════════════════════════════════════════════
    
    Purpose: Learning web security vulnerabilities
    """
    print(banner)


def print_ethical_warning():
    """Display ethical use warning"""
    warning = """
    ⚠️  ETHICAL DISCLAIMER:
    ═══════════════════════════════════════════════════════════════
    This tool is for EDUCATIONAL and AUTHORIZED testing ONLY.
    
    ✅ Permitted Use:
       • Authorized penetration testing
       • Academic learning and research
       • CTF challenges and security labs
       • Your own systems and applications
    
    ❌ Prohibited Use:
       • Unauthorized access attempts
       • Real-world attacks without permission
       • Any illegal activities
    
    By using this tool, you agree to comply with all applicable laws
    and ethical guidelines (OWASP Code of Ethics).
    ═══════════════════════════════════════════════════════════════
    """
    print(warning)


def main():
    """Main function - CLI argument parser"""

    parser = argparse.ArgumentParser(
        description='Educational Payload Generation Framework - XSS Module',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 main.py --module xss
  python3 main.py --module xss --type reflected
  python3 main.py --module xss --type stored --context html
  python3 main.py --module xss --encode url --output json
  python3 main.py --module xss --type reflected --context attribute --encode base64
  python3 main.py --module xss --bypass --output burp --no-banner
  python3 main.py --module xss --bypass --output zap --no-banner
  python3 main.py --module xss --bypass --output all --no-banner

For more information: https://github.com/yourusername/xss-payload-generator
        """
    )

    # ── Required ──────────────────────────────────────────────────────────────
    parser.add_argument(
        '--module',
        choices=['xss', 'sqli', 'cmdi'],
        required=True,
        help='Select vulnerability module'
    )

    # ── XSS-specific ──────────────────────────────────────────────────────────
    parser.add_argument(
        '--type',
        choices=['reflected', 'stored', 'dom', 'all'],
        default='all',
        help='XSS type: reflected, stored, dom, or all (default: all)'
    )

    parser.add_argument(
        '--context',
        choices=['html', 'attribute', 'javascript', 'all'],
        default='all',
        help='HTML context: html, attribute, javascript, or all (default: all)'
    )

    parser.add_argument(
        '--encode',
        choices=['none', 'url', 'base64', 'hex'],
        default='none',
        help='Encoding method: none, url, base64, hex (default: none)'
    )

    parser.add_argument(
        '--output',
        choices=['cli', 'json', 'txt', 'burp', 'zap', 'all'],
        default='cli',
        help=(
            'Output format: cli, json, txt, burp, zap, all\n'
            '  cli  - Print to terminal\n'
            '  json - Export JSON file\n'
            '  txt  - Export plain text catalog\n'
            '  burp - Export Burp Suite Intruder list\n'
            '  zap  - Export OWASP ZAP Fuzzer list\n'
            '  all  - Export all formats at once\n'
            '(default: cli)'
        )
    )

    parser.add_argument(
        '--bypass',
        action='store_true',
        help='Include WAF bypass techniques and evasion examples'
    )

    parser.add_argument(
        '--explain',
        action='store_true',
        help='Include detailed explanations for each payload'
    )

    parser.add_argument(
        '--stats',
        action='store_true',
        help='Show payload statistics summary'
    )

    parser.add_argument(
        '--defensive',
        action='store_true',
        help='Show defensive notes and WAF countermeasures'
    )

    parser.add_argument(
        '--no-banner',
        action='store_true',
        help='Suppress banner and ethical warning prompt'
    )

    args = parser.parse_args()

    # ── Banner / ethics gate ──────────────────────────────────────────────────
    if not args.no_banner:
        print_banner()
        print_ethical_warning()
        confirm = input("\n⚠️  Do you agree to use this tool ethically? (yes/no): ").strip().lower()
        if confirm not in ['yes', 'y']:
            print("\n❌ User declined ethical terms. Exiting...")
            sys.exit(0)
        print("\n✅ Proceeding with payload generation...\n")

    # ── Route: XSS ────────────────────────────────────────────────────────────
    if args.module == 'xss':
        try:
            from modules.xss_module import XSSGenerator
        except ImportError as e:
            print(f"\n❌ Error: Could not import XSS module")
            print(f"Details: {e}")
            print("Make sure xss_module.py exists in the modules/ folder")
            sys.exit(1)

        generator = XSSGenerator()

        # ── Stats only ────────────────────────────────────────────────────────
        if args.stats:
            stats = generator.get_stats()
            print("\n📊 Payload Statistics:")
            print(f"   Total payloads : {stats['total_payloads']}")
            print(f"   By type        : {stats['by_type']}")
            print(f"   By severity    : {stats['by_severity']}")
            print()

        # ── Defensive notes only ──────────────────────────────────────────────
        if args.defensive:
            generator.display_defensive_notes()
            sys.exit(0)

        # ── Generate payloads ─────────────────────────────────────────────────
        payloads = generator.generate(
            xss_type=args.type if args.type != 'all' else None,
            context=args.context if args.context != 'all' else None,
            encoding=args.encode if args.encode != 'none' else None,
            include_bypass=args.bypass,
            include_explanation=args.explain
        )

        # ── Output routing ────────────────────────────────────────────────────
        output_map = {
            'cli':  lambda: generator.display_cli(payloads),
            'json': lambda: generator.export_json(payloads),
            'txt':  lambda: generator.export_txt(payloads),
            'burp': lambda: generator.export_burp(payloads),
            'zap':  lambda: generator.export_zap(payloads),
        }

        if args.output == 'all':
            print("\n📦 Exporting all formats...")
            generator.export_json(payloads)
            generator.export_txt(payloads)
            generator.export_burp(payloads)
            generator.export_zap(payloads)
            print("\n✅ All formats exported to payloads/output/")
        else:
            output_map[args.output]()

        print(f"\n✅ Generated {len(payloads)} XSS payload templates")

    # ── Route: SQLi / CmdI (future) ───────────────────────────────────────────
    elif args.module == 'sqli':
        print("\n⚠️  SQL Injection module not yet implemented")
        print("Coming soon in future updates!")
        sys.exit(0)

    elif args.module == 'cmdi':
        print("\n⚠️  Command Injection module not yet implemented")
        print("Coming soon in future updates!")
        sys.exit(0)


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Operation cancelled by user (Ctrl+C)")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error occurred: {e}")
        sys.exit(1)
