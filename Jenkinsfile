pipeline {
    agent any

    environment {
        DOCKERHUB_USERNAME = '500prella'
        IMAGE_NAME = '500prella/flask-discord-webhook'
        ANSIBLE_HOST_KEY_CHECKING = 'False'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build \
                        -t ${IMAGE_NAME}:${BUILD_NUMBER} \
                        -t ${IMAGE_NAME}:latest \
                        .
                '''
            }
        }

        stage('Docker Login') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-creds',
                        usernameVariable: 'DOCKER_USERNAME',
                        passwordVariable: 'DOCKER_PASSWORD'
                    )
                ]) {
                    sh '''
                        echo "$DOCKER_PASSWORD" | \
                        docker login \
                        --username "$DOCKER_USERNAME" \
                        --password-stdin
                    '''
                }
            }
        }

        stage('Push Docker Image') {
            steps {
                sh '''
                    docker push ${IMAGE_NAME}:${BUILD_NUMBER}
                    docker push ${IMAGE_NAME}:latest
                '''
            }
        }

        stage('Test SSH with Ansible') {
            steps {
                sshagent(credentials: ['ec2-ssh-key']) {
                    sh '''
                        ansible all \
                            -i inventory.ini \
                            -m ping
                    '''
                }
            }
        }

        stage('Deploy with Ansible') {
            steps {
                withCredentials([
                    string(
                        credentialsId: 'discord-webhook-url',
                        variable: 'DISCORD_WEBHOOK_URL'
                    )
                ]) {
                    sshagent(credentials: ['ec2-ssh-key']) {
                        sh '''
                            ansible-playbook \
                                -i inventory.ini \
                                deploy-playbook.yml \
                                -e "docker_image=${IMAGE_NAME}:${BUILD_NUMBER}" \
                                -e "discord_webhook_url=$DISCORD_WEBHOOK_URL"
                        '''
                    }
                }
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully.'
        }

        failure {
            echo 'Pipeline failed. Check the Console Output.'
        }

        always {
            sh 'docker logout || true'
        }
    }
}