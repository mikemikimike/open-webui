import { describe, expect, it } from 'vitest';
import { getSendableFiles } from './chatQueue';

describe('getSendableFiles', () => {
	it('omits failed files while preserving files that are ready to send', () => {
		const ready = { id: 'ready', status: 'uploaded' };
		const failed = { id: 'failed', status: 'error' };

		expect(getSendableFiles([ready, failed])).toEqual([ready]);
	});

	it('keeps files that are still uploading so the queue can wait for them', () => {
		const uploading = { id: 'uploading', status: 'uploading' };

		expect(getSendableFiles([uploading])).toEqual([uploading]);
	});
});
