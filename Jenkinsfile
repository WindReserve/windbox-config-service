pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo 'Building Docker image..'
                sh 'docker build . -t config-service:latest'
            }
        }
        stage('Test') {
            steps {
                echo 'Testing..'
                sh 'docker build . -t config-service:test --target test-env'
                sh 'touch tests/results.xml'
                sh 'docker run --rm -v $(pwd)/tests/results.xml /config-service/tests/results.xml config-service:test'
            }
        }
        stage('Deploy production') {
            when {
                branch 'main'
            }
            steps {
                echo 'Deploying....'
            }
        }

        stage('Deploy staging') {
            when {
                branch 'develop'
            }
            steps {
                echo 'Deploying....'
            }
        }
    }
    post {
        always {
            junit 'tests/results.xml'
        }
    }
}