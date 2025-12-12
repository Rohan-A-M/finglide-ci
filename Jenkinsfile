pipeline {
    agent any

    environment {
        ARTIFACT_DIR = '/tmp/finglide-artifacts'
        TIMESTAMP = sh(script: 'date +%Y%m%d-%H%M%S', returnStdout: true).trim()
    }

    stages {
        stage('Pre-check') {
            steps {
                echo "Checking Python availability..."
                sh 'python3 --version'
            }
        }
        stage('Build') {
            steps {
                echo "Building FinGlide Script..."
                sh 'ls -l'
            }
        }
        stage('Verify') {
            steps {
                echo "Verifying script integrity..."
                sh 'python3 -m py_compile credit_score.py'
            }
        }
        stage('Test') {
            steps {
                echo "Running Unit Tests..."
                sh 'python3 -m unittest test_credit_score.py'
            }
        }
        stage('Package') {
            steps {
                echo "Packaging artifacts..."
                sh "cp credit_score.py credit_score_${TIMESTAMP}.py"
            }
        }
        stage('Deploy') {
            steps {
                echo "Deploying to ${ARTIFACT_DIR}..."
                sh "mkdir -p ${ARTIFACT_DIR}"
                sh "cp credit_score_${TIMESTAMP}.py ${ARTIFACT_DIR}/"
            }
        }
    }
}
