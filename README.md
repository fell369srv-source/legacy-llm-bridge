# Legacy LLM Bridge

<div align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge" alt="Python">
  <img src="https://img.shields.io/badge/Protocols-SOAP%20%7C%20FTP%20%7C%20PL%2FSQL%20%7C%20COBOL-orange?style=for-the-badge" alt="Protocols">
  <img src="https://img.shields.io/badge/Integration-Legacy%20to%20Modern-purple?style=for-the-badge" alt="Integration">
  <br>
  <a href="#protocols">Protocols</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#usage">Usage</a> •
  <a href="#examples">Examples</a>
</div>

---

## 🎯 What is this?

**Bridge for integrating modern LLMs with legacy enterprise systems** — SOAP web services, mainframes, Oracle PL/SQL, and COBOL batch jobs.

## 🔄 Supported Protocols

| Protocol | Description | Status |
|----------|-------------|--------|
| **SOAP** | Web services integration | ✅ Active |
| **FTP/SFTP** | Mainframe file transfer | ✅ Active |
| **Oracle PL/SQL** | Stored procedure calls | ✅ Active |
| **COBOL** | Batch job execution | ✅ Active |
| **REST** | Modern API fallback | ✅ Active |

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│              Legacy LLM Bridge                          │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ┌──────────────────────────────────────────────────┐  │
│  │                  LLM Layer                        │  │
│  │         (GPT-4, Claude, Llama, etc.)             │  │
│  └────────────────────┬─────────────────────────────┘  │
│                       │                                 │
│              ┌────────▼────────┐                       │
│              │   Bridge Layer  │                       │
│              │  (Protocol Adapters)                    │
│              └────────┬────────┘                       │
│                       │                                 │
│        ┌──────────────┼──────────────┐                 │
│        │              │              │                 │
│        ▼              ▼              ▼                 │
│   ┌────────┐    ┌────────┐    ┌────────┐              │
│   │  SOAP  │    │  FTP   │    │ Oracle │              │
│   │Adapter │    │Adapter │    │Adapter │              │
│   └────┬───┘    └────┬───┘    └────┬───┘              │
│        │             │             │                   │
│        ▼             ▼             ▼                   │
│   ┌────────┐    ┌────────┐    ┌────────┐              │
│   │Legacy  │    │Mainframe│   │Oracle  │              │
│   │System  │    │  (IBM)  │   │Database│              │
│   └────────┘    └────────┘    └────────┘              │
│                                                        │
└─────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

```python
from bridge import LegacyLLMBridge

# Initialize bridge
bridge = LegacyLLMBridge(
    soap_endpoint='http://legacy.system.com/api',
    llm_model='gpt-4-turbo'
)

# Call a legacy procedure
result = bridge.call_procedure(
    'GET_CUSTOMER_DATA',
    {'customer_id': '12345'}
)
print(result)
```

## 📊 SOAP Integration Example

```python
# Call SOAP web service
soap_response = bridge.call_procedure(
    procedure_name='GET_ACCOUNT_BALANCE',
    params={
        'account_number': '123456789',
        'currency': 'USD'
    }
)

# Parse response
balance = soap_response.get('balance')
currency = soap_response.get('currency')
```

## 🔧 Configuration

```python
# Bridge configuration
bridge = LegacyLLMBridge(
    soap_endpoint='http://legacy.system.com/api',
    llm_model='gpt-4-turbo',
    timeout_seconds=30,
    max_retries=3,
    logging_level='INFO'
)
```

## 📈 Performance

| Metric | Value |
|--------|-------|
| SOAP Call Latency | 100-500ms |
| FTP Transfer Speed | 10-100 MB/s |
| Oracle Procedure | 50-200ms |
| COBOL Batch | 1-5 min |

---

<div align="center">
  <strong>Built by Felipe Bianchi</strong> •
  <a href="https://github.com/fell369srv-source">GitHub</a> •
  <a href="mailto:felipecesarbianchi@gmail.com">Email</a>
</div>
