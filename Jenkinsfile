pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo 'Building Docker image..'
                sh label: 'Building Production Docker Image', script: "docker build . -t config-service:$BUILD_TAG"
            }
        }
        stage('Test') {
            steps {
                sh label: 'Building Testing Docker Image', script: 'docker build . -t config-service:test --target test-env'
                sh label: 'Create result and coverage files', script: 'touch tests/results.xml tests/coverage.xml'
                sh label: 'Run tests in Docker image', script: 'docker run --rm -v $(pwd)/tests/results.xml:/config-service/tests/results.xml -v $(pwd)/tests/coverage.xml:/config-service/tests/coverage.xml config-service:test'
                // env.BRANCH_NAME_URLENCODED = sh returnStdout: true, script: 'echo $BRANCHNAME | sed -e \'s/\\//%252F/g\''
                // sh label: "View Code Coverage Report", script: "export BRANCH_NAME_URLENCODED=$(echo $BRANCHNAME | sed -e \'s/\\//%252F/g\') && echo '${JOB_URL}job/$BRANCH_NAME_URLENCODED/$BUILD_NUMBER/cobertura/'"
            }
        }

        stage('Deploy') {
            when {
                branch 'develop'
            }
            steps {
                echo 'Deploying....'
                sh label: 'Tag Docker Image', script: "docker tag config-service:$BUILD_TAG localhost:5000/config-service:latest"
                sh label: 'Push Docker Image to private registry', script: 'docker push localhost:5000/config-service:latest'
                // run pipline in github.com/windreserve/windbox
                // instead of rebuilding the same pipeline here
                //
                build job: 'WindBox/main', wait: false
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
            step([$class: 'CoberturaPublisher', autoUpdateHealth: false, autoUpdateStability: false, coberturaReportFile: '**/coverage.xml', failUnhealthy: false, failUnstable: false, maxNumberOfBuilds: 0, onlyStable: false, sourceEncoding: 'ASCII', zoomCoverageChart: false, enableNewAPi: true])
        }
    }
}