import codecs

filepath = 'index.html'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

scriptToInject = """
    <script>
      window.addEventListener('error', function(e) {
        document.body.innerHTML += '<div style="color:red; background:white; position:fixed; top:0; left:0; z-index:9999; padding:20px; border:2px solid red;">' + e.message + '<br>' + e.filename + ':' + e.lineno + '</div>';
      });
      window.addEventListener('unhandledrejection', function(e) {
        document.body.innerHTML += '<div style="color:red; background:white; position:fixed; top:0; left:0; z-index:9999; padding:20px; border:2px solid red;">Unhandled Promise: ' + e.reason + '</div>';
      });
    </script>
"""

if "window.addEventListener('error'" not in content:
    content = content.replace('</head>', scriptToInject + '</head>')
    with codecs.open(filepath, 'w', 'utf-8') as f:
        f.write(content)
    print("Injected error boundary!")
