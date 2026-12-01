# Swarm deployment commands for Empiria website
# Environment variables stored in .env file (never committed)

# Load environment variables from .env file
set dotenv-load := true

# Build website
build:
    hugo --minify

# Build for localhost and serve it at http://localhost:8080 (Ctrl-C to stop)
serve port="8080":
    rm -rf .serve
    hugo --baseURL http://localhost:{{port}}/ --destination .serve
    cd .serve && python3 -m http.server {{port}}



# Deploy to Swarm (build + upload, no verification)
deploy: build
    swarm-cli feed upload ./public \
      --identity empiria-website \
      --topic-string "empiria-website-main" \
      --stamp $SWARM_BATCH_ID \
      --index-document index.html \
      --error-document 404.html \
      --pin

# Verify deployment (check uploaded content)
verify:
    swarm-cli feed print --identity empiria-website --topic-string "empiria-website-main"
    echo ""
    echo "Testing local access..."
    curl -s http://r2d2:1633/bzz/$SWARM_FEED_MANIFEST/ | head -20
    echo ""
    echo "Testing gateway access..."
    curl -s -I https://empiria.eth.limo | head -5

# Check Swarm status
status:
    swarm-cli status
    echo ""
    echo "Stamp status:"
    swarm-cli stamp show $SWARM_BATCH_ID

# Show current configuration
show-config:
    echo "Batch ID: $SWARM_BATCH_ID"
    echo "Feed Manifest: $SWARM_FEED_MANIFEST"



# Full deployment workflow (build + deploy + verify)
deploy-all: build deploy verify

