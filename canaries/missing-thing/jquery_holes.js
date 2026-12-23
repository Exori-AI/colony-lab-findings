// Do two of the listed jquery holes work through the capital-Q package? Usage: node jquery_holes.js <folder with node_modules>
// Needs jsdom in <folder>. Runs only against a page it makes itself.
const path = require('path'), dir = path.resolve(process.argv[2]), name = process.argv[3];
const from = n => require(require.resolve(n, { paths: [dir] }));
const { window } = new (from('jsdom').JSDOM)('<p>page</p>', { url: 'http://localhost/' });
global.window = window; global.document = window.document;
const $ = from(name), out = { name, says: $.fn.jquery };
// CVE-2019-11358: deep extend writes to Object.prototype
$.extend(true, {}, JSON.parse('{"__proto__": {"planted": 1}}'));
out['CVE-2019-11358'] = ({}).planted === 1; delete Object.prototype.planted;
// CVE-2012-6708: a selector with HTML inside is turned into elements
try { out['CVE-2012-6708'] = $("p[title='<img src=x>']").filter('img').length > 0; } catch (e) { out['CVE-2012-6708'] = false; out.threw = String(e.message).slice(0, 60); }
console.log(JSON.stringify(out));
