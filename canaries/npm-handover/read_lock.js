// the lockfile reader on its own: require('./read_lock.js')(text). It lives in lock.js, so that one can be downloaded and run as a single file
module.exports=require('./lock.js').read;
