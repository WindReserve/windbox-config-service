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
                sh 'poetry run ci'
            }
        }
        stage('Deploy') {
            steps {
                echo 'Deploying....'
            }
        }
    }
}