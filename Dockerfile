# Docker Hub is unreachable from the anysites build worker (three consecutive
# builds failed resolving registry-1.docker.io). ECR Public mirrors the same
# Docker Official Image, one tag for one tag.
FROM public.ecr.aws/docker/library/nginx:alpine
COPY . /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
RUN rm -f /usr/share/nginx/html/nginx.conf
EXPOSE 3000
CMD ["nginx", "-g", "daemon off;"]
