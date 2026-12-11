#!/usr/bin/env python3
"""
XSS Scanner - Educational Purpose Only

This tool is for educational purposes only.
Use only in authorized testing environments with proper permission.

WARNING: This tool should only be used for:
- Learning about web security vulnerabilities
- Authorized penetration testing
- Educational security research

Unauthorized testing of websites or systems is illegal and unethical.
Always obtain explicit permission before testing any target.
"""

import requests
import re
import urllib.parse
from bs4 import BeautifulSoup


class Scanner:
    """
    XSS Scanner class that discovers and tests for Cross-Site Scripting vulnerabilities.

    Features:
    - Website crawling to discover all links and forms
    - XSS testing through form submission
    - XSS testing through URL parameters
    - Bilingual (Arabic/English) reporting
    """

    def __init__(self, url, block_links=None):
        """
        Initialize the scanner with target URL and optional link blocking.

        Args:
            url (str): The target URL to scan
            block_links (list, optional): Links to exclude from scanning. Defaults to [].
        """
        self.session = requests.Session()
        self.target_url = url.rstrip('/')
        self.target_links = []
        self.avoid_block_links = block_links if block_links else []

    def get_links(self, url):
        """
        Extract all href links from a webpage.

        Args:
            url (str): The URL to extract links from

        Returns:
            list: List of href values found on the page
        """
        try:
            response = self.session.get(url, timeout=10)
            return re.findall('(?:href=")(.*?)"', str(response.content))
        except Exception as e:
            print(f"[!] Error fetching links from {url}: {e}")
            return []

    def crawl(self, url=None):
        """
        Crawl the target website to discover all reachable links.

        This method recursively crawls the website starting from the target URL,
        collecting all internal links while avoiding blocked links.

        Args:
            url (str, optional): The URL to start crawling from. Defaults to target_url.
        """
        if url is None:
            url = self.target_url

        href_links = self.get_links(url)
        for link in href_links:
            # Normalize the link
            link = urllib.parse.urljoin(url, link)

            # Remove fragment identifiers
            if "#" in link:
                link = link.split("#")[0]

            # Only follow internal links that aren't blocked
            if url in link and link not in self.target_links and link not in self.avoid_block_links:
                self.target_links.append(link)
                print(f"[+] Discovered: {link}")
                self.crawl(link)

    def get_forms(self, url):
        """
        Extract all HTML forms from a webpage.

        Args:
            url (str): The URL to extract forms from

        Returns:
            list: List of BeautifulSoup form elements
        """
        try:
            response = self.session.get(url, timeout=10)
            parsed_html = BeautifulSoup(response.content.decode(errors="ignore"), "html.parser")
            return parsed_html.findAll("form")
        except Exception as e:
            print(f"[!] Error fetching forms from {url}: {e}")
            return []

    def submit_forms(self, form, value, url):
        """
        Submit a form with the given value for XSS testing.

        Args:
            form: BeautifulSoup form element
            value (str): The value to inject for XSS testing
            url (str): The base URL where the form is located

        Returns:
            requests.Response: The server's response to the form submission
        """
        action = form.get("action")
        post_url = urllib.parse.urljoin(url, action) if action else url
        method = form.get("method", "get").lower()

        input_list = form.findAll("input")

        post_data = {}

        for input_element in input_list:
            input_name = input_element.get("name")
            input_type = input_element.get("type", "hidden")
            input_value = input_element.get("value", "")

            # Only inject into text-type fields
            if input_type == "text":
                input_value = value
            elif input_type == "search":
                input_value = value

            if input_name:
                post_data[input_name] = input_value

        try:
            if method == "post":
                return self.session.post(post_url, data=post_data, timeout=10)
            return self.session.get(post_url, params=post_data, timeout=10)
        except Exception as e:
            print(f"[!] Error submitting form at {url}: {e}")
            return None

    def test_xss_in_form(self, form, url):
        """
        Test a form for XSS vulnerability.

        Injects a script tag into form fields and checks if the payload
        appears in the response, indicating a potential XSS vulnerability.

        Args:
            form: BeautifulSoup form element to test
            url (str): The URL where the form is located

        Returns:
            bool: True if XSS vulnerability detected, False otherwise
        """
        # XSS payload - reflected XSS test
        javascript_script = "<sCript>alert('XSS');</sCript>"

        response = self.submit_forms(form, javascript_script, url)
        if response is None:
            return False

        # Check if the payload appears in the response (reflected XSS)
        content = response.content.decode(errors="ignore")
        return javascript_script in content

    def test_xss_in_url(self, url):
        """
        Test a URL parameter for XSS vulnerability.

        Injects a script tag into URL parameters and checks if the payload
        appears in the response, indicating a potential XSS vulnerability.

        Args:
            url (str): The URL to test for XSS

        Returns:
            bool: True if XSS vulnerability detected, False otherwise
        """
        # XSS payload - reflected in URL parameter
        javascript_script = "<sCript>alert('XSS');</sCript>"

        # Inject the payload into the URL's query parameters
        parsed_url = urllib.parse.urlparse(url)
        query_params = urllib.parse.parse_qs(parsed_url.query)

        # Add our payload to the first parameter or add a new one
        if "q" in query_params or "param" in query_params or "page" in query_params:
            # Inject into existing parameter
            for param in query_params:
                query_params[param] = [query_params[param][0] + javascript_script]
        else:
            # Add new parameter
            query_params["test"] = [javascript_script]

        # Rebuild the URL with the injected payload
        new_query = urllib.parse.urlencode(query_params, doseq=True)
        test_url = urllib.parse.urlunparse((
            parsed_url.scheme,
            parsed_url.netloc,
            parsed_url.path,
            parsed_url.params,
            new_query,
            parsed_url.fragment
        ))

        try:
            response = self.session.get(test_url, timeout=10)
            content = response.content.decode(errors="ignore")
            return javascript_script in content
        except Exception as e:
            print(f"[!] Error testing URL {url}: {e}")
            return False

    def run_scanner(self):
        """
        Run the complete XSS scanning process.

        Tests all discovered forms and URL parameters for XSS vulnerabilities.
        Reports findings in both Arabic and English.
        """
        print("\n" + "="*60)
        print("XSS SCANNER - Starting Security Assessment")
        print("="*60)
        print(f"\nTarget: {self.target_url}")
        print(f"Total links discovered: {len(self.target_links)}")
        print("\n[*] scanning for XSS vulnerabilities...\n")

        xss_findings = []

        # Test all discovered forms
        for link in self.target_links:
            forms = self.get_forms(link)
            for form in forms:
                print(f"[+] Testing form in {link}")
                is_vulnerable_to_xss = self.test_xss_in_form(form, link)
                if is_vulnerable_to_xss:
                    finding = {
                        "type": "XSS Form Vulnerability",
                        "location": link,
                        "details": "Form-based XSS vulnerability detected"
                    }
                    xss_findings.append(finding)
                    print("\n\n[*******] Arabic: تم العثور على ثغرة XSS في " + link)
                    print("\n[*******] English: XSS Vulnerability Found in " + link)
                    print("\n[*******] Form details:")
                    print(form)
                    print("\n")

            # Test URLs with parameters for XSS
            if "=" in link or "?" in link:
                print(f"[+] Testing URL in {link}")
                is_vulnerable_to_xss = self.test_xss_in_url(link)
                if is_vulnerable_to_xss:
                    finding = {
                        "type": "XSS URL Parameter Vulnerability",
                        "location": link,
                        "details": "URL parameter XSS vulnerability detected"
                    }
                    xss_findings.append(finding)
                    print("\n\n[*******] Arabic: تم العثور على ثغرة XSS في الرابط: " + link)
                    print("\n[*******] English: XSS Vulnerability Found in URL: " + link)
                    print("\n[*******] Injected payload would execute in URL parameters")
                    print("\n")

        # Summary
        print("\n" + "="*60)
        print("SCAN COMPLETE")
        print("="*60)
        print(f"\nTotal links tested: {len(self.target_links)}")
        print(f"Forms tested: {sum(len(self.get_forms(l)) for l in self.target_links)}")

        if xss_findings:
            print(f"\n⚠️  XSS Vulnerabilities Found: {len(xss_findings)}")
            print("   Please review the findings above and report them to the appropriate team.")
        else:
            print("\n✓ No XSS vulnerabilities detected in tested forms/URLs")
            print("[Note: This doesn't guarantee the application is secure,")
            print("       only that no vulnerabilities were found in the tested vectors.]")

        return xss_findings


def main():
    """
    Main entry point for the XSS scanner.

    Usage: python scanner.py <target_url>

    Example: python scanner.py http://example.com
    """
    import sys

    if len(sys.argv) < 2:
        print("Usage: python scanner.py <target_url>")
        print("Example: python scanner.py http://example.com")
        sys.exit(1)

    target_url = sys.argv[1]

    # Validate URL format
    if not target_url.startswith(('http://', 'https://')):
        target_url = 'http://' + target_url

    print("\n" + "="*60)
    print("XSS Scanner - Educational Tool")
    print("="*60)
    print("\n⚠️  WARNING: This tool is for educational purposes only!")
    print("   Only use in authorized testing environments.")
    print("   Unauthorized testing is illegal and unethical.\n")

    block_links = input("Enter links to block (comma-separated, or press Enter to skip): ").strip()
    block_list = [link.strip() for link in block_links.split(',') if link.strip()] if block_links else []

    print("\n" + "-"*60)
    print("Starting scan...")
    print("-"*60 + "\n")

    scanner = Scanner(target_url, block_list)
    scanner.crawl()

    print(f"\n[+] Discovered {len(scanner.target_links)} links")
    print("[+] Starting XSS vulnerability testing...\n")

    findings = scanner.run_scanner()

    print("\n" + "="*60)
    if findings:
        print("Vulnerabilities detected - see details above")
    else:
        print("No vulnerabilities detected in tested vectors")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()