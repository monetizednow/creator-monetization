FROM node:22-alpine
LABEL org.opencontainers.image.title="MonetizedNow creator monetization tools" \
      org.opencontainers.image.description="YouTube and TikTok monetization calculators for the command line" \
      org.opencontainers.image.url="https://monetizednow.com" \
      org.opencontainers.image.documentation="https://monetizednow.github.io/creator-monetization" \
      org.opencontainers.image.source="https://github.com/monetizednow/creator-monetization" \
      org.opencontainers.image.licenses="MIT"
WORKDIR /app
COPY js/package.json js/README.md js/LICENSE ./
COPY js/src ./src
USER node
ENTRYPOINT ["node", "src/cli.js"]
CMD ["help"]
