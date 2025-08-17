echo "📦 Installing dependencies..."
pkg update -y
pkg install -y python git

echo "🐍 Installing Python modules..."
pip install --upgrade pip
pip install requests

echo "📁 Setting up script..."
SCRIPT_DIR=$HOME/jwt-gen-tool
mkdir -p "$SCRIPT_DIR"
curl -o "$SCRIPT_DIR/main.py" https://raw.githubusercontent.com/purplecheat05/JWT-Token-Generator-Script/refs/heads/main/main.py

echo "✅ Installed at $SCRIPT_DIR"

echo ""
echo "🔁 To run the tool:"
echo "cd $SCRIPT_DIR && python main.py"
