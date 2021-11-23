pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo 'Building Docker image..'
                sh 'docker build . -t config-service:latest'
                sh 'docker tag config-service:latest localhost:5000/config-service:latest'
                sh 'docker push localhost:5000/config-service:latest'
            }
        }
        stage('Test') {
            steps {
                echo 'Testing..'
                sh 'docker build . -t config-service:test --target test-env'
                sh 'touch tests/results.xml'
                sh 'docker run --rm -v $(pwd)/tests/results.xml:/config-service/tests/results.xml config-service:test'
            }
        }
        stage('Deploy production') {
            when {
                branch 'main'
            }
            steps {
                echo 'Deploying....'
                sh 'docker-compose up -d'
            }
        }

        stage('Deploy') {
            // when {
            //     branch 'develop'
            // }
            steps {
                echo 'Deploying....'
                // run pipline in github.com/windreserve/windbox
                // instead of rebuilding the same pipeline here
                //
                build 'windbox-deploy'
                // git pull deploy repo
                // ansible playbook 
                // ansiblePlaybook {
                //     playbook: '/path/to/playbook',
                //     inventory: '/path/to/inventory'
                // }
                // sh 'docker-compose down'
                // sh 'docker container prune -f'
                // sh 'docker-compose up -d'
            }
        }
    }
    post {
        always {
            junit 'tests/results.xml'
        }
    }
}