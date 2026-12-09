pipeline {
    agent any

    options {
        buildDiscarder(logRotator(numToKeepStr: '10'))
        timestamps()
    }

    environment {
        AWS_ACCESS_KEY_ID     = credentials('aws-access-key-id')
        AWS_SECRET_ACCESS_KEY = credentials('aws-secret-access-key')
        AWS_DEFAULT_REGION    = 'ap-southeast-2'
        S3_BUCKET             = 'jenkins-s3-practical-yourname-123'
    }

    stages {
        stage('Checkout & Metadata') {
            steps {
                sh '''
                    git rev-parse --short HEAD > commit_sha.txt
                    echo "Branch parameter: ${TARGET_BRANCH}"
                    echo "Short SHA: $(cat commit_sha.txt)"
                '''
            }
        }

        stage('Unit Tests') {
            steps {
                sh '''
                    python3 -m unittest discover -v
                '''
            }
        }

        stage('Package Artifact') {
            steps {
                sh '''
                    SHORT_SHA=$(cat commit_sha.txt)
                    SAFE_BRANCH=$(echo "${TARGET_BRANCH}" | sed 's#^\\*/##' | tr '/' '-')
                    mkdir -p artifacts
                    ARTIFACT_NAME="build-${SAFE_BRANCH}-${SHORT_SHA}-#${BUILD_NUMBER}.txt"
                    {
                        echo "Branch: ${TARGET_BRANCH}"
                        echo "Commit: $(git rev-parse HEAD)"
                        echo "Build:  #${BUILD_NUMBER}"
                    } > "artifacts/${ARTIFACT_NAME}"
                    echo "${ARTIFACT_NAME}" > artifacts/latest_artifact_name.txt
                    cat "artifacts/${ARTIFACT_NAME}"
                '''
            }
        }

        stage('Promote Main to S3') {
            when {
                expression { return params.TARGET_BRANCH == '*/main' }
            }
            steps {
                sh '''
                    ARTIFACT_NAME=$(cat artifacts/latest_artifact_name.txt)
                    aws s3 cp "artifacts/${ARTIFACT_NAME}" "s3://$S3_BUCKET/releases/${ARTIFACT_NAME}"
                    aws s3 ls "s3://$S3_BUCKET/releases/"
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'artifacts/*.txt', fingerprint: true, allowEmptyArchive: true
        }
        success {
            echo "Pipeline succeeded for ${TARGET_BRANCH}"
        }
        failure {
            echo "Pipeline failed — check Unit Tests or Git output above."
        }
    }
}
