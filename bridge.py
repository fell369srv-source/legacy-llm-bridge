import requests
from lxml import etree

class LegacyLLMBridge:
    def __init__(self, soap_endpoint: str, llm_model: str):
        self.soap_endpoint = soap_endpoint
        self.llm_model = llm_model
        
    def call_procedure(self, procedure_name: str, params: dict) -> dict:
        soap_body = self._build_soap_body(procedure_name, params)
        response = requests.post(
            self.soap_endpoint,
            data=soap_body,
            headers={'Content-Type': 'text/xml'}
        )
        return self._parse_soap_response(response.text)
        
    def _build_soap_body(self, procedure_name: str, params: dict) -> str:
        return f'''<?xml version="1.0"?>
<soap:Envelope>
  <soap:Body>
    <{procedure_name}>
      {self._params_to_xml(params)}
    </{procedure_name}>
  </soap:Body>
</soap:Envelope>'''
        
    def _params_to_xml(self, params: dict) -> str:
        return ''.join(f'<{k}>{v}</{k}>' for k, v in params.items())
        
    def _parse_soap_response(self, xml: str) -> dict:
        root = etree.fromstring(xml)
        return {child.tag: child.text for child in root.iterchildren()}
