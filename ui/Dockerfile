# Use Node.js base image
FROM node:18-alpine AS build

# Set working directory
WORKDIR /app

# Copy package files and install dependencies
COPY package*.json ./
RUN npm install

# Copy app source and build
COPY . .
RUN npm run build

# Use Nginx to serve the built app
FROM nginx:alpine

# Set correct permissions
RUN mkdir -p /var/log/nginx && chmod -R 777 /var/log/nginx

COPY --from=build /app/dist /usr/share/nginx/html

# Expose port 85
EXPOSE 85

# Run Nginx as root
CMD ["nginx", "-g", "daemon off;"]
