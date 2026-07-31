FROM jenkins/jenkins:lts-jdk17

USER root

RUN apt-get update && \
    apt-get install -y \
        docker.io \
        git \
        ansible \
        openssh-client && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

USER jenkins