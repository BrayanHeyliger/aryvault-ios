import {BiometricAuth} from '@aparajita/capacitor-biometric-auth';
import {SecureStorage} from '@aparajita/capacitor-secure-storage';
import {Purchases} from '@revenuecat/purchases-capacitor';
import {Filesystem, Directory, Encoding} from '@capacitor/filesystem';
import {InAppReview} from '@capacitor-community/in-app-review';
window.__AVN={Purchases,BiometricAuth,SecureStorage,Filesystem,Directory,Encoding,InAppReview};
