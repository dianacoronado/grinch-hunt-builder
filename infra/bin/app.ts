#!/usr/bin/env node
import 'source-map-support/register';
import { App } from 'aws-cdk-lib';
import { HuntBuilderSiteStack } from '../lib/site-stack';

const app = new App();
new HuntBuilderSiteStack(app, 'GrinchHuntBuilderSite', {
  env: { account: process.env.CDK_DEFAULT_ACCOUNT, region: process.env.CDK_DEFAULT_REGION ?? 'us-east-1' },
});
