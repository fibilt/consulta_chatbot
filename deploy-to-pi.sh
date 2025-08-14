#!/bin/bash

# Deploy Ana Olivares Chatbot to Raspberry Pi
# Usage: ./deploy-to-pi.sh [PI_HOST] [PI_USER]

PI_HOST=${1:-"raspberrypi.local"}
PI_USER=${2:-"pi"}
PROJECT_NAME="ana-olivares-chatbot"

echo "🚀 Deploying Ana Olivares Chatbot to Raspberry Pi..."
echo "Target: $PI_USER@$PI_HOST"

# Check if secrets file exists
if [ ! -f ".streamlit/secrets.toml" ]; then
    echo "❌ Error: .streamlit/secrets.toml not found!"
    echo "Please create it from the example file and configure your webhook URL."
    exit 1
fi

# Create deployment directory on Pi
echo "📁 Creating deployment directory..."
ssh $PI_USER@$PI_HOST "mkdir -p ~/$PROJECT_NAME"

# Copy files to Pi
echo "📤 Copying files to Raspberry Pi..."
rsync -avz --exclude='.git' \
          --exclude='__pycache__' \
          --exclude='*.pyc' \
          --exclude='app_broken.py' \
          . $PI_USER@$PI_HOST:~/$PROJECT_NAME/

# Install Docker on Pi (if not installed)
echo "🐳 Checking Docker installation..."
ssh $PI_USER@$PI_HOST "command -v docker >/dev/null 2>&1 || {
    echo 'Installing Docker...'
    curl -fsSL https://get.docker.com -o get-docker.sh
    sh get-docker.sh
    sudo usermod -aG docker $PI_USER
    rm get-docker.sh
}"

# Install Docker Compose (if not installed)
echo "🔧 Checking Docker Compose..."
ssh $PI_USER@$PI_HOST "command -v docker-compose >/dev/null 2>&1 || {
    echo 'Installing Docker Compose...'
    sudo pip3 install docker-compose
}"

# Build and start the application
echo "🏗️  Building and starting application..."
ssh $PI_USER@$PI_HOST "cd ~/$PROJECT_NAME && docker-compose down && docker-compose up -d --build"

# Check health
echo "🏥 Checking application health..."
sleep 10
ssh $PI_USER@$PI_HOST "docker-compose -f ~/$PROJECT_NAME/docker-compose.yml ps"

echo "✅ Deployment complete!"
echo "🌐 Access your chatbot at: http://$PI_HOST:8503"
echo "📊 Monitor logs: ssh $PI_USER@$PI_HOST 'cd ~/$PROJECT_NAME && docker-compose logs -f'"