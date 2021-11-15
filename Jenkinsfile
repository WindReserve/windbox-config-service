pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo 'Building..'
                echo 'Installing Poetry..'
                sh 'make ci'
            }
        }
        stage('Test') {
            steps {
                echo 'Testing..'
                sh '/var/lib/jenkins/.local/bin/poetry env use python3.8'
                sh '/var/lib/jenkins/.local/bin/poetry install'
                sh '/var/lib/jenkins/.local/bin/poetry run ci'
            }
        }
        stage('Deploy') {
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