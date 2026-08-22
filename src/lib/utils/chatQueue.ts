export const getSendableFiles = <T extends { status?: string }>(files: T[] = []) =>
	files.filter((file) => file.status !== 'error');
