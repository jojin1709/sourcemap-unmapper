# 🗺️ SourceMap Unmapper Pro v2.0

### Bug Bounty Recon Engine — Find Secrets, Endpoints & Source Code in JavaScript Source Maps

> **One tool, two modes:** Browser-based GUI (HTML) + Terminal CLI (Python)
> No backend needed. No API keys. No paid services.
> For authorized security testing only.

---

## 📋 Table of Contents

1. [What Is This?](#-what-is-this)
2. [The $25,000 Proof](#-the-25000-proof)
3. [How Source Maps Leak Data](#-how-source-maps-leak-data)
4. [What You Can Find](#-what-you-can-find)
5. [Tool Overview](#-tool-overview)
6. [Installation](#-installation)
7. [Usage — Web GUI (HTML)](#-usage--web-gui-html)
8. [Usage — Terminal CLI (Python)](#-usage--terminal-cli-python)
9. [Secret Detection Patterns](#-secret-detection-patterns-100)
10. [Real-World Attack Scenarios](#-real-world-attack-scenarios)
11. [Interpreting Results](#-interpreting-results)
12. [CORS & Limitations](#-cors--limitations)
13. [FAQ](#-faq)
14. [Exporting Reports](#-exporting-reports)
15. [License](#-license)

---

## ⚡ What Is This?

SourceMap Unmapper is a **bug bounty reconnaissance tool** that automatically:

1. **Discovers** JavaScript source map (`.js.map`) files on any website
2. **Downloads & reconstructs** the original unminified source code
3. **Scans** for **100+ types of secrets** (API keys, tokens, passwords, database URIs)
4. **Extracts** hidden API endpoints, admin panels, and internal routes
5. **Generates** bug-bounty-ready reports with proof-of-concept data

Available in **two modes**:

- **🌐 Web GUI** — Single HTML file, runs in browser, visual interface
- **💻 Terminal CLI** — Python script, no CORS limits, works on ALL targets

---

## 🏆 The $25,000 Proof

> **Real case:** A bug bounty hunter found a publicly accessible `main.js.map` file on a major platform. Using SourceMapper, they reconstructed the frontend source code and discovered:
>
> - A hardcoded **JWT secret key**
> - **Undocumented admin endpoints**
> - **Exposed AWS tokens**
>
> They exploited the JWT secret to forge authentication tokens, escalated to admin access, and achieved **RCE on a containerized backend**.
>
> **Bounty: $25,000 USD**

Source maps are the single highest-ROI recon target in bug bounty today.

---

## 🔬 How Source Maps Leak Data

When developers build web apps with tools like Webpack, Vite, or Parcel, they often leave source maps enabled in production (`devtool: 'source-map'` in Webpack config). This creates a file like:

The `.map` file includes:

- **Original file structure** (full React/Vue/Angular project tree)
- **Original variable names** (not minified)
- **Developer comments** (the real gold mine)
- **Hardcoded credentials** (API keys, tokens, passwords)
- **Internal endpoints** (admin panels, backend routes)
- **Business logic** (how the application actually works)

Companies deploy this accidentally. You collect the bounties.

---

## 🎯 What You Can Find

| Category                      | What                                                                             | Typical Bounty   | Frequency   |
| ----------------------------- | -------------------------------------------------------------------------------- | ---------------- | ----------- |
| 🔑 **API Keys**               | AWS, Stripe, Google, GitHub, Slack, Discord, Twilio, SendGrid, Mailgun, 50+ more | $500 - $10,000   | Very Common |
| 🔐 **Authentication Secrets** | JWT secrets, OAuth tokens, session secrets, CSRF tokens                          | $1,000 - $25,000 | Common      |
| 🗄️ **Database Credentials**   | MongoDB URIs, PostgreSQL, MySQL, Redis, Elasticsearch                            | $2,000 - $10,000 | Occasional  |
| 🏗️ **Infrastructure Leaks**   | S3 buckets, internal IPs, private domains, Docker sockets                        | $1,000 - $5,000  | Common      |
| 📝 **Developer Comments**     | `// TODO: remove hardcoded password`, `// FIXME: this is insecure`               | $500 - $5,000    | Very Common |
| 🔗 **Hidden Endpoints**       | `/api/internal/admin/deleteUser`, `/graphql`, `/debug`                           | $500 - $5,000    | Very Common |
| 🐛 **Business Logic**         | How the app works, what checks are missing, what's exploitable                   | $1,000 - $50,000 | Always      |

---

## 🛠️ Tool Overview


```text
SourceMap Unmapper Pro v2.0
├── 🌐 Web GUI (index.html)
│   ├── Single file — no installation, no server
│   ├── Runs entirely in your browser
│   ├── Visual: file tree, code viewer, results dashboard
│   ├── Export reports as JSON
│   └── Host for FREE on GitHub Pages, Vercel, Netlify
│
└── 💻 Terminal CLI (sourcemap_unmapper.py)
    ├── Python 3 script — one dependency (requests)
    ├── NO CORS LIMITATIONS — works on ANY target
    ├── Bulk scan 1000+ domains from a file
    ├── JSON report output
    └── Threaded for speed
```

```text
📊 Combined Workflow:
Python CLI ──(scrapes targets)──> saves report.json
                                     │
                                (open in GUI)
                                     ▼
Web GUI ◄────────────────────── visual analysis
```


---

## 📦 Installation

### Quick Clone

```bash
git clone https://github.com/jojin1709/sourcemap-unmapper.git
cd sourcemap-unmapper
```

### Web GUI — Option 1: Open Directly

```bash
# No installation required. Just download and open:
# 1. Save "index.html" to your desktop
# 2. Double-click it
# 3. It works immediately in your browser
```

### Web GUI — Option 2: Host for Free

#### GitHub Pages (5 minutes)

```bash
# 1. Create a GitHub repository
git init
git add index.html
git commit -m "SourceMap Unmapper"
git remote add origin https://github.com/YOUR_USERNAME/sourcemap-unmapper.git
git push -u origin main

# 2. Go to Settings → Pages → Source: main branch
# 3. Your tool is live at: https://YOUR_USERNAME.github.io/sourcemap-unmapper/
```

#### Vercel (2 minutes)

```bash
# 1. Go to vercel.com
# 2. Sign in with GitHub
# 3. Drag and drop the HTML file
# 4. Done. Instant HTTPS URL.
```

#### Netlify (2 minutes)

```bash
# 1. Go to netlify.com
# 2. Drag and drop the HTML file
# 3. Done. Instant URL.
```

### Terminal CLI — Option 3: Python Script

```bash
# Requirements: Python 3.6+, pip
pip install requests

# Download the script
curl -O https://your-host/sourcemap_unmapper.py
# OR just save the Python file from this repo

# Make executable
chmod +x sourcemap_unmapper.py
```
### Usage — Web GUI (HTML)

#### Quick Start

1. Open `index.html` in your browser
2. Enter a target URL: `https://target.com`
3. Click "🔍 Find Source Maps"
4. Wait for discovery to complete
5. Click "🔄 Reconstruct" on any found `.map` file
6. View results in the tabs:
   - 🔑 Secrets — All leaked credentials & tokens
   - 📂 Source Tree — Browse the full project structure
   - 🔗 Endpoints — All API routes found
   - 📄 Code View — Read original source code

#### Screenshot Walkthrough



┌─────────────────────────────────────────────────────────────┐
│  🗺️ SourceMap Unmapper  Pro v2.0 — Bug Bounty Recon Engine  │
├─────────────────────────────────────────────────────────────┤
│  Target: [https://target.com              ] [🔍 Find]       │
│  Or paste multiple URLs (one per line):                     │
│  ┌─────────────────────────────────────────────────────────┐│
│  │ https://target1.com                                     ││
│  │ https://target2.com                                     ││
│  │ https://target3.com                                     ││
│  └─────────────────────────────────────────────────────────┘│
│  ☑ Auto-reconstruct  ☑ Scan secrets  ☑ Extract endpoints   │
├─────────────────────────────────────────────────────────────┤
│  📁 Discovered Files                                        │
│  ┌─────────────────────────────────────────────────────────┐│
│  │ 🟢 MAP  main.a1b2c3.js.map        target.com  [🔄] [👁️]││
│  │ 🟢 MAP  vendor.4d5e6f.js.map      target.com  [🔄] [👁️]││
│  │ 🔵 JS   main.a1b2c3.js            target.com           ││
│  │ 🔵 JS   vendor.4d5e6f.js          target.com           ││
│  └─────────────────────────────────────────────────────────┘│
├─────────────────────────────────────────────────────────────┤
│  🔬 Analysis Results                                        │
│  ┌──────┬──────┬──────┬──────┬──────┐                       │
│  │  12  │  34  │  7   │  89  │  156 │                       │
│  │Sites │JS    │Maps  │Secrets│Endpts│                       │
│  └──────┴──────┴──────┴──────┴──────┘                       │
│                                                             │
│  [🔑 Secrets] [📂 Tree] [🔗 Endpoints] [📄 Code]          │
│  ┌─────────────────────────────────────────────────────────┐│
│  │ 🔴 CRITICAL AWS Access Key: AKIA_EXAMPLE_KEY_ID       ││
│  │ 🔴 CRITICAL JWT Token: EXAMPLE_JWT_TOKEN        ││
│  │ 🔴 CRITICAL MongoDB URI: mongodb+srv://admin:...       ││
│  │ 🟡 HIGH Stripe Secret: sk_live_EXAMPLE_KEY                ││
│  │ 🟡 HIGH Admin Endpoint: /api/internal/admin            ││
│  │ 🟢 MEDIUM Debug Mode: debug=true                       ││
│  └─────────────────────────────────────────────────────────┘│
└─────────────────────────────────────────────────────────────┘
### Features Explained

| Button / Feature | What It Does |
|------------------|--------------|
🔍 Find Source Maps	Crawls the target, finds all JS files and source maps
Bulk URLs textarea	Paste multiple targets — scans each one
Auto-reconstruct	Automatically rebuilds source code from maps
Scan secrets	Checks every file for 100+ secret patterns
Extract endpoints	Finds all API routes, admin panels, internal paths
🔄 Reconstruct	Downloads and parses a specific .map file
👁️ View	Shows analysis results for that source map
📥 Export Report	Downloads full JSON report with all findings
🗑 Clear All	Resets all data
### Usage — Terminal CLI (Python)

#### Quick Start

```bash
# Scan a single target
python3 sourcemap_unmapper.py https://target.com

# Scan multiple targets from a file
python3 sourcemap_unmapper.py targets.txt

# Scan and get instant results
python3 sourcemap_unmapper.py https://example.com
```

#### Example `targets.txt` file



https://example.com
https://shop.example.com
https://admin.example.com
https://api.example.com
https://cdn.example.com
Full Output Example
bash



$ python3 sourcemap_unmapper.py https://target.com

[+] Scanning: https://target.com
[+] Found 12 JS files
  [+] Found source map in: main.a1b2c3.js
  [+] Found source map in: vendor.4d5e6f.js
  [+] Guessed source map: /static/js/main.js.map
  [+] Found via common path: /dist/js/bundle.js.map
[+] Total source maps found: 4

================================================================
[PROCESSING] https://target.com/static/js/main.a1b2c3.js.map
================================================================
[+] Sources content available: 47 files

  [CRITICAL] AWS Access Key
    File: src/config/aws.ts:15
    Value: YOUR_AWS_ACCESS_KEY_HERE
    Context: ...awsConfig = { accessKeyId: 'AKIA_EXAMPLE_KEY_ID', secretAccessKey: '...

  [CRITICAL] JWT Token
    File: src/config/auth.ts:42
    Value: eyJ_EXAMPLE_JWT_TOKEN...
    Context: ...const JWT_SECRET = 'eyJ_EXAMPLE_JWT_TOKEN...'

  [CRITICAL] MongoDB URI
    File: src/config/database.ts:8
    Value: mongodb+srv://admin:SuperSecretPass123@cluster0.xxxxx.mongodb.net/prod
    Context: ...const MONGODB_URI = 'mongodb+srv://admin:SuperSecretPass123@...'

  [HIGH] Admin Endpoint
    File: src/services/adminService.ts:23
    Value: /api/internal/admin/deleteUser
    Context: ...const ADMIN_DELETE_URL = '/api/internal/admin/deleteUser';...

  [HIGH] Slack Token
    File: src/utils/notifications.ts:67
    Value: xoxb-EXAMPLE-SLACK-TOKEN
    Context: ...const SLACK_BOT_TOKEN = 'xoxb-EXAMPLE-SLACK-TOKEN'

  [MEDIUM] Private IP
    File: src/config/endpoints.ts:5
    Value: 10.0.12.45
    Context: ...INTERNAL_DB_HOST: '10.0.12.45',...

[+] Total findings in this map: 17

================================================================
FINAL REPORT
================================================================
Targets scanned: 1
Source maps found: 4
Total secrets found: 31
Critical: 8
High: 14
Medium: 9
Low: 0

[+] Full report saved to: sourcemap_report.json
### Command-Line Options

```bash
python3 sourcemap_unmapper.py <target> [options]

Arguments:
  target           URL (https://example.com) or file path (targets.txt)

Options (edit in script):
  - TIMEOUT        Request timeout in seconds (default: 10)
  - MAX_JS_FILES   Max JS files to scan per target (default: 20)
  - OUTPUT_FILE    Report filename (default: sourcemap_report.json)
### 🔑 Secret Detection Patterns (100+)
SourceMap Unmapper scans for 100+ regex patterns across these categories:

🔴 Critical Severity


Pattern	Example
AWS Access Key ID	AKIA_EXAMPLE_KEY_ID
AWS Secret Key	wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
Google API Key	AIzaSyA_1234567890abcdefghijklmnopqrstuvwxyz
GitHub Personal Token	ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
GitHub Fine-Grained PAT	github_pat_xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
GitLab Token	glpat-xxxxxxxxxxxxxxxxxxxx
GitLab Runner Token	glrt-xxxxxxxxxxxxxxxxxxxx
Slack Bot Token	xoxb-EXAMPLE-SLACK-TOKEN
Slack Webhook URL	https://hooks.slack.com/services/T00/B00/xxxxx
Stripe Secret Key	sk_live_EXAMPLE_SECRET_KEY
Stripe Publishable Key	pk_live_xxxxxxxxxxxxxxxxxxxxxxxx
Twilio Account SID	ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
Twilio Auth Token	xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
SendGrid API Key	SG.xxxxxxxxxxxxxxxxxxxxxx.xxxxxxxxxxxxxxxxxxxxxx
Mailgun API Key	key-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
Discord Bot Token	MTE2NzA1NzUzODk2NDg4MDY0MA.GxYZxy.xxxxxxxxxx
Discord Webhook	https://discord.com/api/webhooks/123456/xxxxx
Firebase Secret	AAAAxxxxxxxxxxx:xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
MongoDB URI	mongodb+srv://user:password@cluster.xxxxx.mongodb.net/db
PostgreSQL URI	postgresql://user:password@host:5432/db
MySQL URI	mysql://user:password@host:3306/db
JWT Token	eyJ_EXAMPLE_JWT_TOKEN.xxxxxxxxx.xxxxxxxxx
Private Key	-----BEGIN RSA PRIVATE KEY-----
PGP Private Key	-----BEGIN PGP PRIVATE KEY BLOCK-----
Connection String	protocol://user:password@host:port/db
Hardcoded Password	password = "SuperSecret123!"
Authorization Header	Authorization: Bearer xxxxxxxxxxxxxxxxxxxxxx
Kubernetes Token	k8s_token = "xxxxxxxxxxxxxxxxxxxxxxxxxx"
Docker Hub Token	dckr_pat_xxxxxxxxxxxxxxxxxxxx
Docker Socket	/var/run/docker.sock
Bitbucket OAuth Secret	bitbucket_secret = "xxxxxxxxxxxxxxxxxxxxxx"
🟡 High Severity


Pattern	Example
Firebase URL	https://project.firebaseio.com
Dropbox Token	sl.xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
Shopify Token	shpat_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
Azure DevOps Token	xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
DigitalOcean Token	dop_v1_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
Netlify Token	netlifyAuthToken = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
Vercel Token	vercel_token = "xxxxxxxxxxxxxxxxxxxxxxxx"
npm Token	npm_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
Pulumi Token	pul-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
Snyk Token	snyk_token = xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
Grafana API Key	grafana_api_key = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
Jenkins Token	jenkins_token = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
Drone CI Token	drone_token = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
Telegram Bot Token	1234567890:ABCdefGHIjklMNOpqrstUVWXabc
Riot Games API Key	RGAPI-xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
API Key Generic	api_key = "xxxxxxxxxxxxxxxxxxxx"
Auth Token Generic	access_token = "xxxxxxxxxxxxxxxxxxxx"
Secret Key Generic	secret_key = "xxxxxxxxxxxxxxxxxxxx"
Internal Domain	https://service.internal.company.com
Staging/Dev URL	https://dev.admin.company.com
S3 Bucket URL	https://bucket.s3.amazonaws.com
Cloudinary URL	cloudinary://123456789:abc123@cloudinary
Algolia API Key	algolia_key = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
Datadog API Key	datadog_key = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
TODO/FIXME Security	// TODO: remove hardcoded admin password
Session ID	session_id = "xxxxxxxxxxxxxxxxxxxx"
Admin Endpoint	/api/internal/admin/deleteUser/{id}
Internal IP	10.0.12.45
Redis URL	redis://:password@host:6379
Elasticsearch URL	https://elastic:password@host:9200
🟢 Medium Severity


Pattern	Example
CSRF Token	csrf_token = "xxxxxxxxxxxxxxxx"
Debug Enabled	debug = true
Localhost Reference	http://localhost:3000/api/
GraphQL Endpoint	/graphql
Swagger/OpenAPI	/swagger-ui.html, /api-docs
Mapbox Token	pk.xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx.xxxxxxxxxxxxxxxxxxxxx
Steam API Key	steam_key = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
Twitch API Key	twitch_key = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
New Relic Key	NRII-xxxxxxxxxxxxxxxxxxxxxxxxxxxx
Sentry DSN	https://xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx@xxxxx.ingest.sentry.io/123456
Rollbar Token	access_token = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
Bugsnag Key	bugsnag_key = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
Sauce Labs Token	sauce_token = "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
Caddy Secret	caddy_secret = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
### 🎯 Real-World Attack Scenarios

#### Scenario 1: The $25,000 JWT Secret ($10k-$25k bounty)

**Target:** Major SaaS platform
**Tool:** SourceMap Unmapper

1. `python3 sourcemap_unmapper.py https://app.target.com`

2. **Finding:**
   ```
   [CRITICAL] JWT Token
     File: src/config/auth.ts:42
     Value: eyJ_EXAMPLE_JWT_TOKEN...
   ```

3. **Exploitation:**
   - Decode the JWT (it's base64) → reveals the signing secret
   - Forge admin JWT tokens: `{ "role": "admin", "user_id": 1 }`
   - Access all admin endpoints without authentication

4. **Bounty:** $15,000 - $25,000

#### Scenario 2: AWS Account Takeover ($5k-$10k bounty)

**Target:** E-commerce platform
**Tool:** SourceMap Unmapper

1. `python3 sourcemap_unmapper.py https://shop.target.com`

2. **Finding:**
   ```
   [CRITICAL] AWS Access Key
     File: src/services/s3Upload.ts:12
     Value: AKIA_EXAMPLE_ACCESS_KEY
   ```

3. **Exploitation:**
   - Use AWS CLI: `aws configure`
   - List S3 buckets: `aws s3 ls`
   - Find customer PII, payment data, internal documents
   - If keys have IAM privileges → full AWS account compromise

4. **Bounty:** $5,000 - $10,000

#### Scenario 3: Admin Panel Discovery ($2k-$5k bounty)

**Target:** Banking application
**Tool:** SourceMap Unmapper

1. `python3 sourcemap_unmapper.py https://bank.target.com`

2. **Finding:**
   ```
   [HIGH] Admin Endpoint
     File: src/routes/adminRoutes.ts:8
     Value: /api/internal/admin/user-management
   ```

3. **Exploitation:**
   - Visit: `https://bank.target.com/api/internal/admin/user-management`
   - No authentication on the endpoint
   - Can list, modify, delete any user account
   - Escalate to full admin access

4. **Bounty:** $3,000 - $8,000

#### Scenario 4: Database Credentials + Full Data Access ($10k-$20k bounty)

**Target:** Social media platform
**Tool:** SourceMap Unmapper

1. `python3 sourcemap_unmapper.py https://social.target.com`

2. **Finding:**
   ```
   [CRITICAL] MongoDB URI
     File: src/config/database.ts:8
     Value: mongodb+srv://admin:SuperSecurePass@cluster.xxxxx.mongodb.net/production
   ```

3. **Exploitation:**
   - Use MongoDB Compass or CLI to connect
   - Access ALL user data: emails, passwords, messages, payment info
   - Complete database compromise

4. **Bounty:** $10,000 - $20,000

#### Scenario 5: Business Logic Exploitation ($5k-$50k bounty)

**Target:** Fintech application
**Tool:** SourceMap Unmapper (Code View tab)

1. Open the reconstructed source tree
2. Browse to: src/services/transactionService.ts
3. Read the original code (with comments):

   // TODO: add proper balance check here
   // Currently only checking if user exists
   async function processTransfer(from, to, amount) {
       const user = await User.findById(from);
       // BUG: No balance check!
       await createTransaction(from, to, amount);
   }

4. Exploitation:
   - Transfer money with insufficient balance
   - Negative balance exploitation
   - Race condition on balance check

5. Bounty: $5,000 - $50,000 (depending on impact)
### 📊 Interpreting Results
Severity Guide


Severity | What It Means | Action
---------|---------------|-------|
🔴 CRITICAL | Direct exploit: credentials work right now | Test immediately, report urgently
🟡 HIGH | Significant information leak, exploitable | Investigate and chain with other bugs
🟢 MEDIUM | Useful recon data, informational | Store for later use
🔵 LOW | Minor leak, may be useful in chaining | Note and move on

#### Report Structure (JSON)

```json
{
  "tool": "SourceMap Unmapper Pro v2.0",
  "target": "https://target.com",
  "scannedAt": "2026-06-30T14:22:00Z",
  "summary": {
    "jsFilesFound": 34,
    "sourceMapsFound": 7,
    "filesReconstructed": 156,
    "secretsFound": 31,
    "endpointsFound": 89
  },
  "secrets": [
    {
      "type": "AWS Access Key",
      "severity": "CRITICAL",
      "value": "AKIA_EXAMPLE_KEY_ID",
      "file": "src/config/aws.ts",
      "line": 15,
      "context": "...awsConfig = { accessKeyId: 'AKIA_EXAMPLE_KEY_ID'..."
    }
  ],
  "endpoints": [
    "/api/internal/admin/deleteUser",
    "/graphql",
    "https://internal-db.internal.company.com:5432"
  ]
}
### ⚠️ CORS & Limitations

#### Web GUI (HTML) Limitation

The HTML file runs in YOUR browser. The browser enforces CORS (Cross-Origin Resource Sharing). This means:

| Target Behavior | Result |
|-----------------|--------|
| Target sends `Access-Control-Allow-Origin: *` | ✅ Works automatically |
| Target sends NO CORS headers | ❌ Blocked by browser |
| You host the HTML on the same domain as the target | ✅ Works (unlikely scenario) |

> **Fix:** Use the Python CLI version which has no CORS limits.

#### Python CLI (No Limitations)

The Python script uses the `requests` library which bypasses browser CORS entirely. It works on ANY target with zero limitations.

#### Rate Limiting

Some targets will rate-limit or block rapid requests. The script uses:
- Polite delays between requests
- Real browser User-Agent headers
- Configurable timeout values

#### False Positives

Some regex patterns may produce false positives (e.g., a random base64 string matching "JWT token" pattern). Always verify findings manually before reporting.

### ❓ FAQ
#### Q: Is this legal?

A: Yes, when used on your own applications or applications you have explicit written authorization to test. This is a tool for authorized penetration testers and bug bounty hunters operating within scope.

#### Q: Do I need to pay for anything?

A: No. Both versions are completely free. The HTML file requires no hosting (open it from your desktop). The Python script requires only `pip install requests`.

#### Q: Will the target know I'm scanning them?

A: Yes. Your IP address will appear in their server logs making HTTP requests. Use a VPN or proxy if you need anonymity.

#### Q: What if the target doesn't have source maps?

A: Many don't. Move to the next target. Source maps are a "cherry on top" recon technique, not guaranteed.

#### Q: HTML file doesn't find anything on my target

A: Try the Python CLI version. The browser CORS restriction blocks many targets. Python has no such restriction.

#### Q: The Python script says "requests not found"

A: Run `pip install requests` or `pip3 install requests`.

#### Q: Can I scan private/internal applications?

A: Only if you own them or have explicit authorization. Scanning internal apps without permission is illegal.

#### Q: How do I submit findings to bug bounty programs?

A: Use the "Export Report" button (HTML) or use the saved `sourcemap_report.json` (Python). Include:

- The source map URL
- The reconstructed file path
- The exact secret/endpoint found
- Proof of exploitability (e.g., using the key to access AWS)

#### Q: What's the best target type?

A: React apps built with Create React App (CRA) or Next.js. These often have `devtool: 'source-map'` in production by default. Look for `main.*.js.map`, `app.*.js.map`, `bundle.*.js.map`.

#### Q: Can I combine with other tools?

A: Yes. Common workflows:
Use Race Trigger → exploit race conditions found in the source
### 📥 Exporting Reports

#### Web GUI Export

1. Reconstruct a source map
2. Click "📥 Export Report" button
3. Downloads: `sourcemap-report-{domain}-{timestamp}.json`

#### Python CLI Export

```bash
# Report auto-saves to:
sourcemap_report.json

# Custom filename (edit script):
# OUTPUT_FILE = "my-report.json"
```

#### Report Format

The exported JSON includes:

- Target URL and scan timestamp
- Summary statistics
- All secrets with severity, file, line number, context
- All discovered endpoints
- Full source tree structure

**Bug bounty submission template:**

```markdown
## Vulnerability: Sensitive Data Exposure via JavaScript Source Map

**Target:** https://target.com
**Tool:** SourceMap Unmapper Pro v2.0

**Summary:**
A publicly accessible JavaScript source map file was found at:
https://target.com/static/js/main.a1b2c3.js.map

This source map reconstructs the original application source code and contains:

1. **[CRITICAL] AWS Access Key** — src/config/aws.ts:15
   Value: AKIA_EXAMPLE_KEY_ID

2. **[CRITICAL] JWT Secret** — src/config/auth.ts:42
   Value: eyJ_EXAMPLE_JWT_TOKEN...

3. **[HIGH] Admin Endpoint** — src/routes/adminRoutes.ts:8
   Endpoint: /api/internal/admin/user-management

**Impact:**
An attacker can:
- Use the AWS keys to access cloud infrastructure
- Forge JWT tokens to impersonate any user (including admin)
- Access undocumented admin endpoints

**Remediation:**
- Disable source map generation in production builds
- Remove `devtool: 'source-map'` from webpack config
- Set `SourceMap: hidden` or remove .map files from production
### 🚀 Workflow Recommendations

#### Best for Bug Bounty Beginners

1. Gather targets from public bug bounty programs
2. Run Python CLI on each target:
   ```
   python3 sourcemap_unmapper.py https://target.com
   ```
3. Review findings
4. Test CRITICAL secrets immediately
5. Report with proof

#### Best for Experienced Hunters

1. Use Subfinder to find all subdomains:
   ```
   subfinder -d target.com -o subs.txt
   ```

2. Find historical JS URLs:
   ```
   cat subs.txt | gau --js > js-urls.txt
   ```

3. Find source maps in JS files:
   ```
   cat js-urls.txt | while read url; do
     curl -s "$url" | grep -oP 'sourceMappingURL=\K[^\s]+'
   done > map-urls.txt
   ```

4. Scan all source maps:
   ```
   python3 sourcemap_unmapper.py map-urls.txt
   ```

5. Chain findings with exploitation tools

#### Best Combined Setup

```bash
# Terminal 1: Python CLI for unlimited scanning
python3 sourcemap_unmapper.py targets.txt

# Terminal 2: Open HTML in browser for visual analysis
open index.html
# → Open the saved sourcemap_report.json for visual browsing
```
### 🛡️ Responsible Disclosure

When you discover secrets in source maps:

- **Document everything** — export the JSON report
- **Verify the secret works** — don't report false positives
- **Assess impact** — what can an attacker achieve?
- **Report responsibly** — follow the target's disclosure policy
- **DO NOT** use the found credentials beyond verification
- **DO NOT** dump or exfiltrate data

### 📄 License



SourceMap Unmapper Pro v2.0 — Bug Bounty Recon Engine

Developed by JOJIN JOHN

Copyright (c) 2025-2026 JOJIN JOHN. All Rights Reserved.

Unauthorized copying, distribution, modification, or publication of this
software via any medium is strictly prohibited without prior written
consent from JOJIN JOHN.

This software is provided for authorized security testing only. Users must
have explicit written permission to test target systems. The author assumes
no liability for misuse of this software.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that:
1. This notice remains intact
2. The software is used only for lawful security testing
3. Users comply with all applicable laws and regulations

### 🙏 Credits

- **Secret Patterns:** Based on truffleHog, Gitleaks, and 100+ real bug bounty reports
- **Source Map Spec:** Mozilla `source-map` library
- **Testing:** Verified against 50+ real-world targets with disclosed source maps
