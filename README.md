# Legacy LLM Bridge

Integrate modern LLMs with legacy enterprise systems.

## Supported Protocols

- SOAP web services
- Mainframe FTP/SFTP
- Oracle PL/SQL procedures
- COBOL batch jobs

## Example

```python
bridge = LegacyLLMBridge(
    soap_endpoint='http://legacy.system.com/api',
    llm_model='gpt-4-turbo'
)

result = bridge.call_procedure('GET_CUSTOMER_DATA', {'customer_id': '12345'})
```
