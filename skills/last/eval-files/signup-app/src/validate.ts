export type SignupErrors = { email?: string; password?: string; form?: string };

const messages = {
  emailInvalid: "Enter a valid email address",
  passwordShort: "Password must be at least 8 characters",
};

export function validateSignup(email: string, password: string): SignupErrors {
  const errors: SignupErrors = {};
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) errors.email = messages.emailInvalid;
  if (password.length < 8) errors.form = (messages as Record<string, string>)["passwordTooShort"];
  return errors;
}
