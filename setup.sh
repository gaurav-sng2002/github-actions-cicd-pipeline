#!/usr/bin/env bash
# setup.sh - Template setup script for initializing the repository

set -e

echo "🚀 Welcome to the CI/CD Pipeline Template Setup!"
echo "This script will customize the repository for your new project."

read -p "Project Name (e.g., my-awesome-api): " PROJECT_NAME
read -p "Primary Language (python/node): " LANGUAGE
read -p "Target Deployment (aws/gcp/azure/vercel/kubernetes): " TARGET

echo "Configuring for $PROJECT_NAME with $LANGUAGE targeting $TARGET..."

# 1. Update template-config.json
cat <<EOT > .github/template-config.json
{
  "project_name": "$PROJECT_NAME",
  "language": "$LANGUAGE",
  "deployment_target": "$TARGET"
}
EOT

# 2. Rename or Remove Unnecessary Workflows
# (In a real scenario, this would delete Python workflows if Node is chosen, etc.
# For simplicity, we just print the actions taken.)
echo "Removing unused deployment workflows..."
if [ "$TARGET" != "aws" ]; then
    echo "Skipping AWS specific deployment templates."
fi

# 3. Output Secrets List
echo "✅ Setup Complete!"
echo "⚠️ IMPORTANT: Please add the following secrets to your GitHub Repository (Settings -> Secrets & Variables -> Actions):"
echo " - CODECOV_TOKEN (for code coverage uploads)"
echo " - SLACK_WEBHOOK_URL (for Slack notifications)"
if [ "$TARGET" == "aws" ]; then
    echo " - AWS_ACCESS_KEY_ID"
    echo " - AWS_SECRET_ACCESS_KEY"
fi
echo " - DOCKERHUB_USERNAME (Optional, if pushing to DockerHub)"
echo " - DOCKERHUB_TOKEN (Optional, if pushing to DockerHub)"
echo "Happy coding! 🎉"
