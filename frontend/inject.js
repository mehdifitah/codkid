const fs = require('fs');
const indexHtml = fs.readFileSync('index.html', 'utf-8');
const scriptToInject = `
    <script>
      window.addEventListener('error', function(e) {
        document.body.innerHTML += '<div style="color:red; background:white; position:fixed; top:0; left:0; z-index:9999; padding:20px; border:2px solid red;">' + e.message + '<br>' + e.filename + ':' + e.lineno + '</div>';
      });
      window.addEventListener('unhandledrejection', function(e) {
        document.body.innerHTML += '<div style="color:red; background:white; position:fixed; top:0; left:0; z-index:9999; padding:20px; border:2px solid red;">Unhandled Promise: ' + e.reason + '</div>';
      });
    </script>
`;
if (!indexHtml.includes('window.addEventListener')) {
    fs.writeFileSync('index.html', indexHtml.replace('</head>', scriptToInject + '</head>'));
    console.log("Injected error boundary!");
}
