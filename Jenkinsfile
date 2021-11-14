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
                sh 'make ci'
                sh '/var/lib/jenkins/.local/bin/poetry show'
                sh '/var/lib/jenkins/.local/bin/poetry run ci'
            }
        }
        stage('Deploy') {
            steps {
                echo 'Deploying....'
            }
        }
    }
}