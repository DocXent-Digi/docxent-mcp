// Zero-dependency DocXent MCP client (Node 18+). Free tools need no key.
// Usage: node client.mjs search_acquisition_notices '{"village":"Dahiwadi","district":"Satara"}'
//        DOCXENT_KEY=dxk_live_... node client.mjs get_account
const [tool = 'get_coverage', args = '{}'] = process.argv.slice(2);
const headers = { 'Content-Type': 'application/json' };
if (process.env.DOCXENT_KEY) headers.Authorization = 'Bearer ' + process.env.DOCXENT_KEY;
const res = await fetch('https://docxent.com/api/mcp', {
  method: 'POST', headers,
  body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'tools/call', params: { name: tool, arguments: JSON.parse(args) } }),
});
const { result, error } = await res.json();
console.log(JSON.stringify(error || result.structuredContent || result.content, null, 2));
