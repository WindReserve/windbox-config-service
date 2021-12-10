pipeline {
    agent any
    environment {
                    COMMIT_ID = sh(returnStdout: true, script: 'git rev-parse --short HEAD').trim()
    }

    stages {
        stage('Build') {
            steps {
                echo 'Building Docker image..'
                sh label: 'Building Production Docker Image', script: "docker build . -t config-service:$COMMIT_ID"
            }
        }
        stage('Test') {
            steps {
                sh label: 'Create Docker Test Network', script: "docker network create test-net-$COMMIT_ID-$BUILD_NUMBER"
                sh label: 'Start Test DB Container', script: "docker run -d -p 5432:5432 --net test-net-$COMMIT_ID-$BUILD_NUMBER -h test-db-$COMMIT_ID-$BUILD_NUMBER -e POSTGRES_PASSWORD=testpassword -e POSTGRES_DB=config-test --name test-db-$COMMIT_ID-$BUILD_NUMBER postgres"
                sh label: 'Building Testing Docker Image', script: "docker build . -t config-service:test-$COMMIT_ID-$BUILD_NUMBER --target test-env"
                sh label: 'Create result and coverage files', script: "touch tests/results.xml tests/coverage.xml"
                sh label: 'Run tests in Docker image', script: "docker run --rm --net test-net-$COMMIT_ID-$BUILD_NUMBER -v '$(pwd)/tests/results.xml:/config-service/tests/results.xml' -v '$(pwd)/tests/coverage.xml:/config-service/tests/coverage.xml' -e DATABASE_HOST='test-db-$COMMIT_ID-$BUILD_NUMBER' -e DATABASE_PORT=5432 -e SQLALCHEMY_DATABASE_URL='postgresql://postgres:testpassword@test-db-$COMMIT_ID-$BUILD_NUMBER:5432/config-test' config-service:test-$COMMIT_ID-$BUILD_NUMBER"
                sh label: 'Stop Test DB Container', script: "docker stop test-db-$COMMIT_ID-$BUILD_NUMBER && docker rm test-db-$COMMIT_ID-$BUILD_NUMBER && docker network rm test-net-$COMMIT_ID-$BUILD_NUMBER"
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
                sh label: 'Tag Docker Image', script: "docker tag config-service:$COMMIT_ID localhost:5000/config-service:latest"
                sh label: 'Push Docker Image to private registry', script: 'docker push localhost:5000/config-service:latest'

                build job: 'WindBox/main', wait: false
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